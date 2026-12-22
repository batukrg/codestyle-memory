"""Reading and writing the watchlist file."""

import json
from dataclasses import asdict
from pathlib import Path
from typing import Any

from watchlist import Movie, StorageError, Watchlist


def _parse_movie(record: dict[str, Any]) -> Movie:
    movie = Movie(title=record["title"], watched=record["watched"])
    if not isinstance(movie.title, str) or not isinstance(movie.watched, bool):
        raise StorageError(f"Movie record {record} is damaged")
    return movie


def load_watchlist(path: Path) -> Watchlist:
    """Read a watchlist from a JSON file.

    Args:
        path: File to read.

    Returns:
        The stored watchlist, or an empty one if the file does not exist.

    Raises:
        StorageError: If the file is damaged or cannot be read.
    """
    if not path.exists():
        return Watchlist()
    try:
        content = json.loads(path.read_text(encoding="utf-8"))
        return Watchlist(tuple(_parse_movie(record) for record in content["movies"]))
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise StorageError(f"File {path} cannot be read as a watchlist") from error


def save_watchlist(watchlist: Watchlist, path: Path) -> None:
    """Write a watchlist to a JSON file, replacing the old file only after a complete write.

    Args:
        watchlist: Watchlist to store.
        path: File to write.

    Raises:
        StorageError: If the file cannot be written.
    """
    temporary_path = path.with_name(f"{path.name}.tmp")
    content = json.dumps(asdict(watchlist), ensure_ascii=False, indent=2)
    try:
        temporary_path.write_text(content, encoding="utf-8")
        temporary_path.replace(path)
    except OSError as error:
        raise StorageError(f"File {path} cannot be written") from error
