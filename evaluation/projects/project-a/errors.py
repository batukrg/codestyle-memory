"""Exceptions raised by the library."""


class LibraryError(Exception):
    """Base class of every library error."""


class InvalidValueError(LibraryError):
    """A given value is empty, malformed or out of range."""


class DuplicateIdError(LibraryError):
    """The id is already used by another record."""


class BookNotFoundError(LibraryError):
    """No book has the given id."""


class MemberNotFoundError(LibraryError):
    """No member has the given id."""


class LoanNotFoundError(LibraryError):
    """The member does not currently hold the book."""


class BorrowingDeniedError(LibraryError):
    """The member or the book is not eligible for a new loan."""


class StorageError(LibraryError):
    """The library file cannot be read or written."""
