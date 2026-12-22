"""Movies to watch and the errors around them."""

from dataclasses import dataclass, replace


class WatchlistError(Exception):
    """Base class of every watchlist error."""


class DuplicateMovieError(WatchlistError):
    """A movie with the same title is already listed."""


class MovieNotFoundError(WatchlistError):
    """No listed movie has the given title."""


class StorageError(WatchlistError):
    """The watchlist file cannot be read or written."""


@dataclass(frozen=True)
class Movie:
    """A movie and whether it has been watched."""

    title: str
    watched: bool = False


@dataclass(frozen=True)
class Watchlist:
    """The movies in the order they were added."""

    movies: tuple[Movie, ...] = ()


def _is_titled(movie: Movie, title: str) -> bool:
    return movie.title.casefold() == title.casefold()


def _has_movie(watchlist: Watchlist, title: str) -> bool:
    return any(_is_titled(movie, title) for movie in watchlist.movies)


def add_movie(watchlist: Watchlist, title: str) -> Watchlist:
    """Add an unwatched movie to the end of the watchlist.

    Args:
        watchlist: Watchlist to extend.
        title: Title of the movie.

    Returns:
        A watchlist that contains the movie.

    Raises:
        DuplicateMovieError: If the title is already listed, ignoring letter case.
    """
    if _has_movie(watchlist, title):
        raise DuplicateMovieError(f"Movie {title} already exists")
    return replace(watchlist, movies=(*watchlist.movies, Movie(title)))


def mark_watched(watchlist: Watchlist, title: str) -> Watchlist:
    """Mark a movie as watched.

    Args:
        watchlist: Watchlist that contains the movie.
        title: Title of the movie, in any letter case.

    Returns:
        A watchlist in which the movie is watched.

    Raises:
        MovieNotFoundError: If there is no such movie.
    """
    if not _has_movie(watchlist, title):
        raise MovieNotFoundError(f"Movie {title} does not exist")
    movies = tuple(
        replace(movie, watched=movie.watched or _is_titled(movie, title))
        for movie in watchlist.movies
    )
    return replace(watchlist, movies=movies)


def get_unwatched_movies(watchlist: Watchlist) -> tuple[Movie, ...]:
    """Collect the movies that are still to be watched.

    Args:
        watchlist: Watchlist to look in.

    Returns:
        The unwatched movies in list order.
    """
    return tuple(movie for movie in watchlist.movies if not movie.watched)


def build_summary(watchlist: Watchlist) -> str:
    """Describe the watchlist as text.

    Args:
        watchlist: Watchlist to describe.

    Returns:
        A line with the counts, followed by one line per unwatched movie.
    """
    if not watchlist.movies:
        return "No movies"
    total = len(watchlist.movies)
    unwatched = get_unwatched_movies(watchlist)
    counts = f"Movies: {total}, watched: {total - len(unwatched)}, unwatched: {len(unwatched)}"
    return "\n".join((counts, *(f"- {movie.title}" for movie in unwatched)))
