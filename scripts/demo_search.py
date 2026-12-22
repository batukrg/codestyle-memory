"""Search the habit cards from the command line, loading them first if they are not stored yet.

Usage: uv run python scripts/demo_search.py "how to handle errors" --repo project-b
"""

import argparse
import os
import sys
import textwrap
from collections.abc import Sequence
from contextlib import closing
from pathlib import Path

from codestyle_memory.config import get_settings
from codestyle_memory.parser import load_cards
from codestyle_memory.store import HabitStore, SearchResult, StoreUnavailableError

_PROJECT_ROOT = Path(__file__).resolve().parents[1]
_WIDTH = 88
_INDENT = "   "


def main(argv: Sequence[str] | None = None) -> int:
    """Run one search, print the habits found and return the process exit code."""
    args = _parse_args(argv)
    # Output piped on Windows may use a code page without some of the cards' characters.
    sys.stdout.reconfigure(errors="replace")
    settings = get_settings()
    try:
        with closing(HabitStore.from_settings(settings)) as store:
            if not store.list_cards(repo=args.repo):
                _load_habits(store, settings.habits_dir, args.repo)
            results = store.search(args.query, repo=args.repo, top_k=args.top_k)
    except (StoreUnavailableError, OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f'Habits for "{args.query}" ({args.repo or "all repos"}), best match first:')
    for number, result in enumerate(results, start=1):
        print(f"\n{_format_result(number, result)}")
    return 0


def _parse_args(argv: Sequence[str] | None) -> argparse.Namespace:
    """Read the command line."""
    parser = argparse.ArgumentParser(description="Search the stored habit cards by meaning.")
    parser.add_argument("query", help="what the code will do, in English")
    parser.add_argument("--repo", help="only habits learned from this repo, e.g. project-b")
    parser.add_argument("--top-k", type=int, default=3, help="number of habits (default: 3)")
    return parser.parse_args(argv)


def _load_habits(store: HabitStore, habits_dir: Path, repo: str | None) -> None:
    """Store every card of the habits folder.

    Raises:
        NotADirectoryError: If the habits folder does not exist.
        ValueError: If the folder has no card for ``repo``, or no card at all.
    """
    cards, errors = load_cards(habits_dir)
    for path, reason in errors:
        print(f"Skipped {path}: {reason}", file=sys.stderr)
    known_repos = sorted({card.source_repo for card in cards})
    if not cards:
        raise ValueError(f"no habit cards in {habits_dir}")
    if repo is not None and repo not in known_repos:
        raise ValueError(f"no habit cards for repo '{repo}'; known repos: {', '.join(known_repos)}")

    print("Loading habit cards; the first run also downloads the embedding model...", flush=True)
    store.upsert(cards)
    print(f"Loaded {len(cards)} habit cards ({', '.join(known_repos)}).\n")


def _format_result(number: int, result: SearchResult) -> str:
    """Return one habit as readable text: title, origin, rule and example."""
    card = result.card
    lines = [
        f"{number}. {card.title}",
        f"{_INDENT}{card.source_repo}/{card.id} | similarity {result.score:.2f} "
        f"| confidence {card.confidence}",
        "",
        textwrap.fill(card.rule, _WIDTH, initial_indent=_INDENT, subsequent_indent=_INDENT),
    ]
    if card.example:
        lines += ["", textwrap.indent(card.example, _INDENT)]
    return "\n".join(lines)


if __name__ == "__main__":
    # Settings hold paths relative to the project, as they do for the MCP server.
    os.chdir(_PROJECT_ROOT)
    sys.exit(main())
