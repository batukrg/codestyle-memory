"""Read habit cards (markdown with YAML frontmatter) and validate them into `HabitCard`s."""

import re
from pathlib import Path

import yaml
from pydantic import ValidationError

from codestyle_memory.models import HabitCard

_FRONTMATTER = re.compile(r"\A---[ \t]*\n(?P<yaml>.*?)^---[ \t]*$", re.DOTALL | re.MULTILINE)
_HEADING = re.compile(r"^##[ \t]+(?P<title>.+?)[ \t]*$")
# English and Turkish section names; any trailing text ("Example (from the code)") is allowed.
_SECTION_NAME = re.compile(
    r"(?:(?P<counter_example>counter[- ]?example|ters örnek)"
    r"|(?P<example>example|örnek)"
    r"|(?P<rule>rule|kural))\b",
    re.IGNORECASE,
)


class CardParseError(ValueError):
    """A habit card could not be read or failed validation."""


def parse_card(text: str) -> HabitCard:
    """Parse one habit card.

    Args:
        text: Full markdown text of the card.

    Returns:
        The validated card. ``raw_text`` holds the text with a UTF-8 BOM removed and
        line endings normalized to LF.

    Raises:
        CardParseError: If the frontmatter is missing or invalid, or a field fails validation.
    """
    text = text.removeprefix("\ufeff").replace("\r\n", "\n")
    match = _FRONTMATTER.match(text)
    if match is None:
        raise CardParseError("missing or unclosed '---' frontmatter block")

    try:
        frontmatter = yaml.safe_load(match["yaml"])
    except yaml.YAMLError as exc:
        raise CardParseError(f"invalid YAML in frontmatter: {exc}") from exc
    if not isinstance(frontmatter, dict):
        raise CardParseError("frontmatter must be a mapping of field: value")

    sections = _split_sections(text[match.end() :])
    try:
        return HabitCard(**{**frontmatter, **sections, "raw_text": text})
    except ValidationError as exc:
        raise CardParseError(_describe(exc)) from exc


def load_cards(directory: Path) -> tuple[list[HabitCard], list[tuple[Path, str]]]:
    """Read every ``*.md`` card under ``directory`` (recursively).

    A bad card does not stop the others from loading: it is reported in the error list.
    A card whose id was already seen in an earlier file of the same source repo is reported
    as a duplicate, because both would map to the same stored point.

    Args:
        directory: Folder to search, e.g. ``habits/``.

    Returns:
        The valid cards, and a ``(path, error message)`` pair for each rejected file.

    Raises:
        NotADirectoryError: If ``directory`` does not exist or is not a folder.
    """
    if not directory.is_dir():
        raise NotADirectoryError(f"not a directory: {directory}")

    cards: list[HabitCard] = []
    errors: list[tuple[Path, str]] = []
    first_seen: dict[tuple[str, str], Path] = {}
    for path in sorted(directory.rglob("*.md")):
        try:
            card = parse_card(path.read_text(encoding="utf-8"))
        except (CardParseError, OSError, UnicodeDecodeError) as exc:
            errors.append((path, str(exc)))
            continue
        key = (card.source_repo, card.id)
        if key in first_seen:
            message = (
                f"duplicate id '{card.id}' in repo '{card.source_repo}' "
                f"(first defined in {first_seen[key]})"
            )
            errors.append((path, message))
            continue
        first_seen[key] = path
        cards.append(card)
    return cards, errors


def _split_sections(body: str) -> dict[str, str]:
    """Return the text under each known ``##`` heading, keyed by `HabitCard` field name.

    Headings inside fenced code blocks are ignored. Unknown headings end the previous
    section and are skipped; if a section repeats, the first one wins.
    """
    sections: dict[str, str] = {}
    field: str | None = None
    lines: list[str] = []
    in_fence = False

    def flush() -> None:
        if field is not None:
            sections.setdefault(field, "\n".join(lines).strip())

    for line in body.split("\n"):
        heading = None if in_fence else _HEADING.match(line)
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
        if heading is None:
            lines.append(line)
            continue
        flush()
        name = _SECTION_NAME.match(heading["title"])
        field = name.lastgroup if name else None
        lines = []
    flush()
    return sections


def _describe(exc: ValidationError) -> str:
    """Turn a pydantic error into one readable line such as ``confidence: Field required``."""
    parts = []
    for error in exc.errors():
        location = ".".join(str(part) for part in error["loc"])
        parts.append(f"{location}: {error['msg']}" if location else error["msg"])
    return "; ".join(parts)
