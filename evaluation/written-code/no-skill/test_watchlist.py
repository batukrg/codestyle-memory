import pytest

from watchlist import (
    CorruptFileError,
    DuplicateMovieError,
    MovieNotFoundError,
    Watchlist,
)


@pytest.fixture
def watchlist():
    movies = Watchlist()
    movies.add("Alien")
    movies.add("Kış Uykusu")
    return movies


def titles(movies):
    return [movie.title for movie in movies]


def test_mark_watched_removes_movie_from_unwatched(watchlist):
    assert titles(watchlist.unwatched()) == ["Alien", "Kış Uykusu"]
    watchlist.mark_watched("alien")
    assert titles(watchlist.unwatched()) == ["Kış Uykusu"]


@pytest.mark.parametrize("title", ["Alien", "  ALIEN "])
def test_add_duplicate_raises(watchlist, title):
    with pytest.raises(DuplicateMovieError):
        watchlist.add(title)
    assert len(watchlist.unwatched()) == 2


def test_add_empty_title_raises(watchlist):
    with pytest.raises(ValueError):
        watchlist.add("  ")


def test_mark_unknown_movie_raises(watchlist):
    with pytest.raises(MovieNotFoundError, match="Heat"):
        watchlist.mark_watched("Heat")


def test_summary(watchlist):
    assert Watchlist().summary() == "The watchlist is empty."
    watchlist.mark_watched("Alien")
    assert watchlist.summary() == (
        "2 total, 1 watched, 1 to watch.\nTo watch: Kış Uykusu"
    )
    watchlist.mark_watched("Kış Uykusu")
    assert watchlist.summary() == "2 total, 2 watched, 0 to watch."


def test_save_and_load_round_trip(watchlist, tmp_path):
    path = tmp_path / "movies.json"
    watchlist.mark_watched("Alien")
    watchlist.save(path)
    loaded = Watchlist.load(path)
    assert titles(loaded.unwatched()) == ["Kış Uykusu"]
    assert loaded.summary() == watchlist.summary()
    assert list(tmp_path.iterdir()) == [path]


def test_load_missing_file_gives_empty_list(tmp_path):
    assert Watchlist.load(tmp_path / "missing.json").unwatched() == []


@pytest.mark.parametrize(
    "content",
    [
        b"",
        b"{not json",
        b"\xff\xfe\xfa",
        b'{"title": "Alien"}',
        b'["Alien"]',
        b'[{"title": "Alien"}]',
        b'[{"title": "Alien", "watched": "no"}]',
        b'[{"title": " ", "watched": false}]',
        b'[{"title": "Alien", "watched": false}, {"title": "alien", "watched": true}]',
    ],
)
def test_load_corrupt_file_raises_and_keeps_file(tmp_path, content):
    path = tmp_path / "movies.json"
    path.write_bytes(content)
    with pytest.raises(CorruptFileError):
        Watchlist.load(path)
    assert path.read_bytes() == content
