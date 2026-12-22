"""Records kept by the library."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Book:
    """A title and the number of copies the library owns."""

    book_id: str
    title: str
    author: str
    copies: int = 1


@dataclass(frozen=True)
class Member:
    """A person who can borrow books."""

    member_id: str
    name: str


@dataclass(frozen=True)
class Loan:
    """One copy of a book lent to a member."""

    book_id: str
    member_id: str
    due_on: date
    returned_on: date | None = None


@dataclass(frozen=True)
class Library:
    """Everything the library knows at one moment."""

    books: tuple[Book, ...] = ()
    members: tuple[Member, ...] = ()
    loans: tuple[Loan, ...] = ()


@dataclass(frozen=True)
class ReturnReceipt:
    """Outcome of bringing a book back."""

    library: Library
    fine: int
