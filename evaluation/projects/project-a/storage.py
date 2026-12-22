"""Saving the library as JSON."""

import json
from dataclasses import asdict
from datetime import date
from pathlib import Path
from typing import Any

from errors import StorageError
from models import Book, Library, Loan, Member


def _parse_optional_date(text: str | None) -> date | None:
    if text is None:
        return None
    return date.fromisoformat(text)


def _parse_loan(record: dict[str, Any]) -> Loan:
    return Loan(
        book_id=record["book_id"],
        member_id=record["member_id"],
        due_on=date.fromisoformat(record["due_on"]),
        returned_on=_parse_optional_date(record["returned_on"]),
    )


def _parse_library(content: dict[str, Any]) -> Library:
    return Library(
        books=tuple(Book(**record) for record in content["books"]),
        members=tuple(Member(**record) for record in content["members"]),
        loans=tuple(_parse_loan(record) for record in content["loans"]),
    )


def load_library(path: Path) -> Library:
    """Read the library from a file.

    Args:
        path: File to read.

    Returns:
        The stored library, or an empty one if the file does not exist.

    Raises:
        StorageError: If the file is unreadable or damaged.
    """
    if not path.exists():
        return Library()
    try:
        return _parse_library(json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise StorageError(f"Cannot read {path}: {error}") from error


def save_library(library: Library, path: Path) -> None:
    """Write the library to a file, creating its folder if needed.

    Args:
        library: Library to store.
        path: File to write.

    Raises:
        StorageError: If the file cannot be written.
    """
    content = json.dumps(asdict(library), default=str, indent=2)
    temporary_path = path.with_name(f"{path.name}.tmp")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary_path.write_text(content, encoding="utf-8")
        temporary_path.replace(path)
    except OSError as error:
        raise StorageError(f"Cannot write {path}: {error}") from error
