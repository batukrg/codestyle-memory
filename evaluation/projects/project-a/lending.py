"""Borrowing, returning and late fines."""

from dataclasses import replace
from datetime import date, timedelta

from catalog import get_book, get_member
from errors import BorrowingDeniedError, LoanNotFoundError
from models import Book, Library, Loan, ReturnReceipt

LOAN_DAYS = 14
MAX_ACTIVE_LOANS = 3
DAILY_FINE = 2
MAX_FINE = 50


def _get_active_loans(library: Library) -> tuple[Loan, ...]:
    return tuple(loan for loan in library.loans if loan.returned_on is None)


def _find_active_loan(library: Library, book_id: str, member_id: str) -> Loan:
    for loan in _get_active_loans(library):
        if (loan.book_id, loan.member_id) == (book_id, member_id):
            return loan
    raise LoanNotFoundError(f"Member {member_id} does not hold book {book_id}")


def is_overdue(loan: Loan, today: date) -> bool:
    """Tell whether a loan is still open after its due date.

    Args:
        loan: Loan to check.
        today: Current date.

    Returns:
        True if the book should already be back.
    """
    if loan.returned_on is not None:
        return False
    return today > loan.due_on


def has_reached_limit(library: Library, member_id: str) -> bool:
    """Tell whether a member holds the maximum number of books.

    Args:
        library: Library to look in.
        member_id: Id of the member.

    Returns:
        True if the member cannot take another book.
    """
    held = [loan for loan in _get_active_loans(library) if loan.member_id == member_id]
    return len(held) >= MAX_ACTIVE_LOANS


def has_overdue_loan(library: Library, member_id: str, today: date) -> bool:
    """Tell whether a member is late with any book.

    Args:
        library: Library to look in.
        member_id: Id of the member.
        today: Current date.

    Returns:
        True if at least one loan is overdue.
    """
    return any(loan.member_id == member_id for loan in get_overdue_loans(library, today))


def get_overdue_loans(library: Library, today: date) -> tuple[Loan, ...]:
    """List the loans that are past their due date.

    Args:
        library: Library to look in.
        today: Current date.

    Returns:
        The overdue loans in borrowing order.
    """
    return tuple(loan for loan in library.loans if is_overdue(loan, today))


def count_available(library: Library, book: Book) -> int:
    """Count the copies of a book that are on the shelf.

    Args:
        library: Library to look in.
        book: Book to count.

    Returns:
        Number of copies that can be borrowed.
    """
    lent = [loan for loan in _get_active_loans(library) if loan.book_id == book.book_id]
    return book.copies - len(lent)


def calculate_fine(loan: Loan, today: date) -> int:
    """Calculate the late fine of a loan.

    Args:
        loan: Loan to charge.
        today: Current date, used while the book is not back.

    Returns:
        The fine, zero if the loan is not late.
    """
    days_late = ((loan.returned_on or today) - loan.due_on).days
    if days_late <= 0:
        return 0
    return min(days_late * DAILY_FINE, MAX_FINE)


def calculate_member_fines(library: Library, member_id: str, today: date) -> int:
    """Add up the fines of all loans of a member.

    Args:
        library: Library to look in.
        member_id: Id of the member.
        today: Current date.

    Returns:
        The total fine.

    Raises:
        MemberNotFoundError: If there is no such member.
    """
    member = get_member(library, member_id)
    return sum(
        calculate_fine(loan, today) for loan in library.loans if loan.member_id == member.member_id
    )


def borrow_book(library: Library, book_id: str, member_id: str, today: date) -> Library:
    """Lend a copy of a book to a member.

    Args:
        library: Library to update.
        book_id: Id of the book.
        member_id: Id of the member.
        today: Date of the loan.

    Returns:
        A library that contains the new loan.

    Raises:
        BookNotFoundError: If there is no such book.
        MemberNotFoundError: If there is no such member.
        BorrowingDeniedError: If the member or the book is not eligible.
    """
    book = get_book(library, book_id)
    member = get_member(library, member_id)
    if has_reached_limit(library, member_id):
        raise BorrowingDeniedError(f"{member.name} already holds {MAX_ACTIVE_LOANS} books")
    if has_overdue_loan(library, member_id, today):
        raise BorrowingDeniedError(f"{member.name} has an overdue book")
    if count_available(library, book) < 1:
        raise BorrowingDeniedError(f"No copy of {book.title} is available")
    loan = Loan(book_id, member_id, due_on=today + timedelta(days=LOAN_DAYS))
    return replace(library, loans=(*library.loans, loan))


def return_book(library: Library, book_id: str, member_id: str, today: date) -> ReturnReceipt:
    """Take a book back from a member.

    Args:
        library: Library to update.
        book_id: Id of the book.
        member_id: Id of the member.
        today: Date of the return.

    Returns:
        The updated library and the fine to pay.

    Raises:
        LoanNotFoundError: If the member does not hold the book.
    """
    loan = _find_active_loan(library, book_id, member_id)
    closed_loan = replace(loan, returned_on=today)
    other_loans = tuple(other for other in library.loans if other is not loan)
    updated = replace(library, loans=(*other_loans, closed_loan))
    return ReturnReceipt(updated, calculate_fine(closed_loan, today))
