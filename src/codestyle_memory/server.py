"""MCP server that lets AI coding assistants store and query habit cards over stdio.

Stdout belongs to the MCP protocol, so nothing here may print; the SDK logs to stderr.
Tool docstrings and parameter descriptions are what the assistant reads to choose a tool.
"""

from collections.abc import Iterator
from contextlib import closing, contextmanager
from pathlib import Path
from threading import Lock
from typing import Annotated

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

from codestyle_memory import __version__
from codestyle_memory.config import get_settings
from codestyle_memory.metrics import analyze_repo
from codestyle_memory.metrics.base import RepoMetrics
from codestyle_memory.models import Category, HabitCard
from codestyle_memory.parser import load_cards
from codestyle_memory.profile import build_style_profile
from codestyle_memory.store import HabitStore, StoreUnavailableError

mcp = MCPServer(
    "codestyle-memory",
    version=__version__,
    instructions=(
        "Remembers how this developer writes code. Before writing or changing code for them, call "
        "get_style_profile for the overall style and search_habits for the task at hand, then "
        "follow the returned rules. To learn habits from a repository, call analyze_metrics, "
        "write habit cards into a subfolder of the folder returned by get_habits_dir, then call "
        "ingest_habits."
    ),
)

_READ_ONLY = ToolAnnotations(read_only_hint=True, open_world_hint=False)

# The SDK runs tools on worker threads, but the embedded database accepts one client at a time.
_store_lock = Lock()

CategoryFilter = Annotated[
    Category | None, Field(description="Only this area of coding style. Omit for all areas.")
]
RepoFilter = Annotated[
    str | None,
    Field(description="Only habits learned from this source_repo name. Omit for all repos."),
]


class HabitSummary(BaseModel):
    """A stored habit without its rule text."""

    id: str
    category: Category
    title: str
    confidence: float
    evidence_count: int
    source_repo: str


class FoundHabit(HabitSummary):
    """A habit returned by a search, with everything needed to follow it."""

    score: float
    rule: str
    example: str
    counter_example: str


class IngestReport(BaseModel):
    """Result of loading a folder of habit cards."""

    ingested: list[str]
    """Ids of the stored cards."""
    rejected: list[str]
    """One ``path: reason`` line for each file that was not stored."""


@mcp.tool(
    annotations=ToolAnnotations(
        read_only_hint=False, destructive_hint=True, idempotent_hint=True, open_world_hint=False
    )
)
def ingest_habits(
    directory: Annotated[
        str | None,
        Field(description="Absolute path of the folder. Omit to use the server's habits folder."),
    ] = None,
) -> IngestReport:
    """Store every habit card (*.md, subfolders included) of a folder in the habit database.

    Call this after writing or editing habit card files; cards cannot be searched before that.
    A card replaces the stored card with the same source_repo and id. Invalid files are
    skipped and listed under `rejected` with the reason: fix them and call this again.
    """
    folder = get_settings().habits_dir if directory is None else _absolute_path(directory)
    try:
        cards, errors = load_cards(folder)
    except NotADirectoryError as exc:
        raise ToolError(str(exc)) from exc
    with _open_store() as store:
        store.upsert(cards)
    return IngestReport(
        ingested=[card.id for card in cards],
        rejected=[f"{path}: {reason}" for path, reason in errors],
    )


@mcp.tool(annotations=_READ_ONLY)
def search_habits(
    query: Annotated[
        str,
        Field(
            min_length=1,
            description="What the code will do, in English, "
            "e.g. 'function that reads a JSON file and handles a missing file'.",
        ),
    ],
    category: CategoryFilter = None,
    repo: RepoFilter = None,
    top_k: Annotated[int, Field(ge=1, le=20, description="Maximum number of habits.")] = 5,
) -> list[FoundHabit]:
    """Find the developer's habits that matter for the code you are about to write.

    Call this BEFORE writing or changing code, once per distinct concern (e.g. error handling,
    then tests), and follow the returned rules and examples. Results are ordered by similarity,
    and the closest habits are returned even if none fits well, so ignore irrelevant ones.
    Treat habits with low confidence as weak hints. For the overall style use get_style_profile.
    """
    with _open_store() as store:
        results = store.search(query, category=category, repo=repo, top_k=top_k)
    return [
        FoundHabit(
            **_summary_fields(result.card),
            score=round(result.score, 3),
            rule=result.card.rule,
            example=result.card.example,
            counter_example=result.card.counter_example,
        )
        for result in results
    ]


@mcp.tool(annotations=_READ_ONLY)
def get_style_profile(repo: RepoFilter = None) -> str:
    """Get a short markdown summary of the developer's coding style.

    Call this once at the start of a coding task to learn the general style: it lists the
    strongest rules of each category. It leaves out examples and weaker rules; use search_habits
    for details about the specific code you are writing.
    """
    with _open_store() as store:
        cards = store.list_cards(repo=repo)
    return build_style_profile(cards)


@mcp.tool(annotations=_READ_ONLY)
def list_habits(category: CategoryFilter = None, repo: RepoFilter = None) -> list[HabitSummary]:
    """List stored habit cards, without their rule text.

    Call this to see what is stored, to find a card's id and source_repo before delete_habit, or
    to pick ids not yet used in a repo. The same id can exist once per source_repo.
    To decide how to write code, use search_habits instead.
    """
    with _open_store() as store:
        cards = store.list_cards(category=category, repo=repo)
    return [HabitSummary(**_summary_fields(card)) for card in cards]


@mcp.tool(
    annotations=ToolAnnotations(
        read_only_hint=False, destructive_hint=True, idempotent_hint=True, open_world_hint=False
    )
)
def delete_habit(
    card_id: Annotated[str, Field(description="Id of the card, e.g. 'naming-001'.")],
    repo: Annotated[str, Field(description="The card's source_repo, as shown by list_habits.")],
) -> str:
    """Delete one habit card of one repo from the habit database.

    Call this only when the user asks to remove a habit. The card's markdown file is kept, so
    ingest_habits stores it again unless the file is removed too.
    """
    with _open_store() as store:
        deleted = store.delete(card_id, repo)
    if not deleted:
        raise ToolError(
            f"no habit card with id '{card_id}' in repo '{repo}'; "
            "use list_habits to see the stored ids and repos"
        )
    return f"Deleted {card_id} of {repo}."


@mcp.tool(annotations=_READ_ONLY)
def analyze_metrics(
    repo_path: Annotated[str, Field(description="Absolute path of the repository's root folder.")],
    exclude: Annotated[
        list[str] | None,
        Field(
            description="Files and folders to leave out, e.g. fixtures, generated or copied code. "
            "A pattern without a slash matches a name at any depth ('migrations', '*_pb2.py'); "
            "one with a slash matches the path from repo_path ('tests/fixtures')."
        ),
    ] = None,
) -> list[RepoMetrics]:
    """Measure the coding style of a repository without running its code.

    Call this first when learning habits from a repository, and use the numbers as evidence for
    habit cards. Returns one entry per language (currently only Python) and scope with naming
    styles, function lengths, type hints, docstrings, imports, quotes, string formatting and error
    handling. The scope is `source` or `tests`: use `source` for the general style and `tests` only
    for testing habits.
    An empty list means there are no supported files. It neither reads nor changes stored habits.
    """
    try:
        return analyze_repo(_absolute_path(repo_path), exclude or ())
    except NotADirectoryError as exc:
        raise ToolError(str(exc)) from exc


@mcp.tool(annotations=_READ_ONLY)
def get_habits_dir() -> str:
    """Return the absolute path of the folder where habit card files are kept.

    Call this before writing habit cards, from any project: the cards of a repository belong in the
    subfolder named after its source_repo, or in _github/<source_repo> if the repository was given
    as a GitHub link. The folder may not exist yet.
    """
    return str(get_settings().habits_dir.resolve())


def main() -> None:
    """Serve MCP requests on stdin/stdout until the client disconnects."""
    mcp.run()


@contextmanager
def _open_store() -> Iterator[HabitStore]:
    """Open the habit store for one tool call.

    Closing it after every call releases the embedded folder, so several assistant sessions,
    each with its own server process, can take turns using it.
    """
    with _store_lock:
        try:
            store = HabitStore.from_settings(get_settings())
        except (StoreUnavailableError, ValueError) as exc:
            raise ToolError(str(exc)) from exc
        with closing(store):
            yield store


def _absolute_path(path: str) -> Path:
    """Reject relative paths: they would be resolved against the server's folder, not the user's."""
    result = Path(path)
    if not result.is_absolute():
        raise ToolError(f"'{path}' is a relative path; pass an absolute path")
    return result


def _summary_fields(card: HabitCard) -> dict[str, object]:
    """Return the values of the `HabitSummary` fields."""
    return card.model_dump(include=set(HabitSummary.model_fields))
