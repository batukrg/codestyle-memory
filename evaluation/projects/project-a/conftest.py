"""Fixtures shared by the tests."""

from datetime import date
from pathlib import Path

import pytest

from lending import borrow_book
from models import Book, Library, Member


@pytest.fixture
def today() -> date:
    """Provide the date on which the tests borrow books.

    Returns:
        A fixed date.
    """
    return date(2026, 3, 1)


@pytest.fixture
def book() -> Book:
    """Provide a book with a single copy.

    Returns:
        The book.
    """
    return Book("b1", "Dune", "Frank Herbert")


@pytest.fixture
def member() -> Member:
    """Provide a member.

    Returns:
        The member.
    """
    return Member("m1", "Ada")


@pytest.fixture
def library(book: Book, member: Member) -> Library:
    """Provide a library without loans.

    Args:
        book: Only book of the library.
        member: First member of the library.

    Returns:
        The library.
    """
    return Library(books=(book,), members=(member, Member("m2", "Alan")))


@pytest.fixture
def lent_library(library: Library, today: date) -> Library:
    """Provide a library whose only book is lent to the first member.

    Args:
        library: Library without loans.
        today: Date of the loan.

    Returns:
        The library with one loan.
    """
    return borrow_book(library, "b1", "m1", today)


@pytest.fixture
def library_path(tmp_path: Path) -> Path:
    """Provide a file path in a folder that does not exist yet.

    Args:
        tmp_path: Temporary folder of the test.

    Returns:
        The path.
    """
    return tmp_path / "data" / "library.json"
