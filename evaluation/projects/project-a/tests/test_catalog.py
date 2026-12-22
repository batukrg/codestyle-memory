"""Tests of books and members."""

import pytest

from catalog import add_book, add_member, get_book, get_member, has_book, has_member
from errors import BookNotFoundError, DuplicateIdError, InvalidValueError, MemberNotFoundError
from models import Book, Library, Member


def test_add_book_keeps_original_library(book: Book) -> None:
    """Adding a book produces a new library."""
    empty = Library()
    updated = add_book(empty, book)
    assert has_book(updated, "b1")
    assert not has_book(empty, "b1")


def test_add_book_rejects_duplicate_id(library: Library, book: Book) -> None:
    """A book id can be used once."""
    with pytest.raises(DuplicateIdError):
        add_book(library, book)


@pytest.mark.parametrize(
    "invalid_book",
    [Book("", "Dune", "Herbert"), Book("b2", " ", "Herbert"), Book("b2", "Dune", "Herbert", 0)],
)
def test_add_book_rejects_invalid_values(library: Library, invalid_book: Book) -> None:
    """Empty texts and zero copies are refused."""
    with pytest.raises(InvalidValueError):
        add_book(library, invalid_book)


def test_add_member_rejects_duplicate_id(library: Library, member: Member) -> None:
    """A member id can be used once."""
    assert has_member(library, "m1")
    with pytest.raises(DuplicateIdError):
        add_member(library, member)


def test_get_returns_matching_record(library: Library, book: Book, member: Member) -> None:
    """Records are found by id."""
    assert get_book(library, "b1") == book
    assert get_member(library, "m1") == member


def test_get_rejects_unknown_id(library: Library) -> None:
    """Unknown ids are reported by type."""
    with pytest.raises(BookNotFoundError):
        get_book(library, "b9")
    with pytest.raises(MemberNotFoundError):
        get_member(library, "m9")
