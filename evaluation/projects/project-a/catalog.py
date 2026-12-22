"""Books and members of the library."""

from dataclasses import replace

from errors import BookNotFoundError, DuplicateIdError, InvalidValueError, MemberNotFoundError
from models import Book, Library, Member


def _require_text(value: str, label: str) -> None:
    if not value.strip():
        raise InvalidValueError(f"The {label} cannot be empty")


def has_book(library: Library, book_id: str) -> bool:
    """Tell whether a book id is registered.

    Args:
        library: Library to look in.
        book_id: Id of the book.

    Returns:
        True if the book exists.
    """
    return any(book.book_id == book_id for book in library.books)


def has_member(library: Library, member_id: str) -> bool:
    """Tell whether a member id is registered.

    Args:
        library: Library to look in.
        member_id: Id of the member.

    Returns:
        True if the member exists.
    """
    return any(member.member_id == member_id for member in library.members)


def add_book(library: Library, book: Book) -> Library:
    """Register a new book.

    Args:
        library: Library to extend.
        book: Book to add.

    Returns:
        A library that contains the book.

    Raises:
        InvalidValueError: If a text is empty or there are no copies.
        DuplicateIdError: If the book id is taken.
    """
    _require_text(book.book_id, "book id")
    _require_text(book.title, "title")
    _require_text(book.author, "author")
    if book.copies < 1:
        raise InvalidValueError(f"Book {book.book_id} needs at least one copy")
    if has_book(library, book.book_id):
        raise DuplicateIdError(f"Book {book.book_id} already exists")
    return replace(library, books=(*library.books, book))


def add_member(library: Library, member: Member) -> Library:
    """Register a new member.

    Args:
        library: Library to extend.
        member: Member to add.

    Returns:
        A library that contains the member.

    Raises:
        InvalidValueError: If a text is empty.
        DuplicateIdError: If the member id is taken.
    """
    _require_text(member.member_id, "member id")
    _require_text(member.name, "name")
    if has_member(library, member.member_id):
        raise DuplicateIdError(f"Member {member.member_id} already exists")
    return replace(library, members=(*library.members, member))


def get_book(library: Library, book_id: str) -> Book:
    """Find a book by its id.

    Args:
        library: Library to look in.
        book_id: Id of the book.

    Returns:
        The matching book.

    Raises:
        BookNotFoundError: If there is no such book.
    """
    for book in library.books:
        if book.book_id == book_id:
            return book
    raise BookNotFoundError(f"Book {book_id} does not exist")


def get_member(library: Library, member_id: str) -> Member:
    """Find a member by id.

    Args:
        library: Library to look in.
        member_id: Id of the member.

    Returns:
        The matching member.

    Raises:
        MemberNotFoundError: If there is no such member.
    """
    for member in library.members:
        if member.member_id == member_id:
            return member
    raise MemberNotFoundError(f"Member {member_id} does not exist")
