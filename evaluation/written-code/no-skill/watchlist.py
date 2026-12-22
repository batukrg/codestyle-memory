"""A small movie watchlist that can be stored as a JSON file."""

import json
import os
from dataclasses import asdict, dataclass
from pathlib import Path


class WatchlistError(Exception):
    """Base class for all watchlist errors."""


class DuplicateMovieError(WatchlistError):
    """The movie is already in the list."""


class MovieNotFoundError(WatchlistError):
    """The movie is not in the list."""


class CorruptFileError(WatchlistError):
    """The file does not contain a valid watchlist."""


@dataclass
class Movie:
    title: str
    watched: bool = False


def _key(title: str) -> str:
    return title.strip().casefold()


class Watchlist:
    """Movies in insertion order; titles are unique, ignoring case."""

    def __init__(self) -> None:
        self._movies: dict[str, Movie] = {}

    def add(self, title: str) -> Movie:
        title = title.strip()
        if not title:
            raise ValueError("Movie title cannot be empty")
        if _key(title) in self._movies:
            raise DuplicateMovieError(f"Movie already in the list: {title}")
        movie = Movie(title)
        self._movies[_key(title)] = movie
        return movie

    def mark_watched(self, title: str) -> Movie:
        movie = self._movies.get(_key(title))
        if movie is None:
            raise MovieNotFoundError(f"Movie not in the list: {title}")
        movie.watched = True
        return movie

    def unwatched(self) -> list[Movie]:
        return [movie for movie in self._movies.values() if not movie.watched]

    def summary(self) -> str:
        total = len(self._movies)
        if total == 0:
            return "The watchlist is empty."
        remaining = self.unwatched()
        text = f"{total} total, {total - len(remaining)} watched, {len(remaining)} to watch."
        if remaining:
            text += "\nTo watch: " + ", ".join(movie.title for movie in remaining)
        return text

    def save(self, path: str | Path) -> None:
        """Write the list to path, keeping the old file intact if writing fails."""
        path = Path(path)
        data = [asdict(movie) for movie in self._movies.values()]
        temp_path = path.with_name(path.name + ".tmp")
        temp_path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        os.replace(temp_path, path)

    @classmethod
    def load(cls, path: str | Path) -> "Watchlist":
        """Read a list from path; a missing file gives an empty list."""
        watchlist = cls()
        try:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
        except FileNotFoundError:
            return watchlist
        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            raise CorruptFileError(f"Not a valid JSON file: {path}") from error

        if not isinstance(data, list):
            raise CorruptFileError(f"Expected a list of movies: {path}")
        for item in data:
            if (
                not isinstance(item, dict)
                or not isinstance(item.get("title"), str)
                or not isinstance(item.get("watched"), bool)
            ):
                raise CorruptFileError(f"Invalid movie entry in {path}: {item!r}")
            try:
                watchlist.add(item["title"]).watched = item["watched"]
            except (ValueError, DuplicateMovieError) as error:
                raise CorruptFileError(f"Invalid movie entry in {path}: {error}") from error
        return watchlist
