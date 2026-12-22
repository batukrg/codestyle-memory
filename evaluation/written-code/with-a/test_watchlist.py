"""Tests of the watchlist and its file."""

from pathlib import Path

import pytest

from storage import load_watchlist, save_watchlist
from watchlist import (
    DuplicateMovieError,
    Movie,
    MovieNotFoundError,
    StorageError,
    Watchlist,
    add_movie,
    build_summary,
    get_unwatched_movies,
    mark_watched,
)


@pytest.fixture
def watchlist() -> Watchlist:
    """Provide a watchlist with one watched and one unwatched movie.

    Returns:
        The watchlist.
    """
    return Watchlist((Movie("Alien", watched=True), Movie("Amélie")))


def test_add_movie_appends_unwatched_movie(watchlist: Watchlist) -> None:
    """A new movie goes to the end of the list and is not watched yet."""
    assert add_movie(watchlist, "Dune").movies == (*watchlist.movies, Movie("Dune", watched=False))


@pytest.mark.parametrize("title", ["Alien", "aLIEN"])
def test_add_movie_rejects_duplicate_title(watchlist: Watchlist, title: str) -> None:
    """A title can be listed only once, whatever its letter case."""
    with pytest.raises(DuplicateMovieError):
        add_movie(watchlist, title)


def test_mark_watched_changes_only_the_named_movie() -> None:
    """Marking one movie leaves the others and the original list as they were."""
    original = Watchlist((Movie("Dune"), Movie("Heat")))
    assert mark_watched(original, "dune").movies == (Movie("Dune", watched=True), Movie("Heat"))
    assert original.movies == (Movie("Dune"), Movie("Heat"))


def test_mark_watched_keeps_watched_movie(watchlist: Watchlist) -> None:
    """Marking a watched movie again changes nothing."""
    assert mark_watched(watchlist, "Alien") == watchlist


def test_mark_watched_rejects_unknown_title(watchlist: Watchlist) -> None:
    """Only a listed movie can be marked."""
    with pytest.raises(MovieNotFoundError):
        mark_watched(watchlist, "Dune")


def test_get_unwatched_movies_leaves_out_watched_ones(watchlist: Watchlist) -> None:
    """Watched movies are not among the unwatched ones."""
    assert get_unwatched_movies(watchlist) == (Movie("Amélie"),)


def test_summary_shows_counts_and_unwatched_titles(watchlist: Watchlist) -> None:
    """The summary counts the movies and names those left to watch."""
    assert build_summary(watchlist) == "Movies: 2, watched: 1, unwatched: 1\n- Amélie"


def test_summary_reports_empty_watchlist() -> None:
    """An empty list has its own summary."""
    assert build_summary(Watchlist()) == "No movies"


def test_save_and_load_keep_watchlist(tmp_path: Path, watchlist: Watchlist) -> None:
    """A saved list is read back unchanged and leaves no temporary file."""
    path = tmp_path / "watchlist.json"
    save_watchlist(watchlist, path)
    assert load_watchlist(path) == watchlist
    assert tuple(tmp_path.iterdir()) == (path,)


def test_load_starts_empty_without_file(tmp_path: Path) -> None:
    """A missing file stands for an empty list."""
    assert load_watchlist(tmp_path / "watchlist.json") == Watchlist()


@pytest.mark.parametrize(
    "content",
    [
        b"",
        b"{broken",
        b"\xff",
        b"[]",
        b"{}",
        b'{"movies": 1}',
        b'{"movies": [{"title": "Dune"}]}',
        b'{"movies": [{"title": 1, "watched": true}]}',
        b'{"movies": [{"title": "Dune", "watched": "false"}]}',
    ],
)
def test_load_rejects_damaged_file(tmp_path: Path, content: bytes) -> None:
    """A damaged file is reported and stays as it is."""
    damaged_path = tmp_path / "watchlist.json"
    damaged_path.write_bytes(content)
    with pytest.raises(StorageError):
        load_watchlist(damaged_path)
    assert damaged_path.read_bytes() == content


def test_save_rejects_unwritable_path(tmp_path: Path, watchlist: Watchlist) -> None:
    """A list cannot be saved over a folder."""
    with pytest.raises(StorageError):
        save_watchlist(watchlist, tmp_path)
