"""Tests of loans and fines."""

from datetime import date, timedelta

import pytest

from errors import BorrowingDeniedError, LoanNotFoundError
from lending import (
    LOAN_DAYS,
    MAX_FINE,
    borrow_book,
    calculate_member_fines,
    count_available,
    get_overdue_loans,
    has_overdue_loan,
    has_reached_limit,
    is_overdue,
    return_book,
)
from models import Book, Library, Member


def test_borrow_takes_copy_from_shelf(lent_library: Library, book: Book) -> None:
    """A lent copy is not available."""
    assert count_available(lent_library, book) == 0


def test_borrow_rejects_unavailable_book(lent_library: Library, today: date) -> None:
    """The last copy cannot be lent twice."""
    with pytest.raises(BorrowingDeniedError, match="No copy"):
        borrow_book(lent_library, "b1", "m2", today)


def test_borrow_rejects_fourth_book(member: Member, today: date) -> None:
    """A member can hold three books."""
    library = Library(books=(Book("b1", "Dune", "Frank Herbert", 4),), members=(member,))
    for _ in range(3):
        library = borrow_book(library, "b1", "m1", today)
    assert has_reached_limit(library, "m1")
    with pytest.raises(BorrowingDeniedError, match="already holds"):
        borrow_book(library, "b1", "m1", today)


def test_borrow_rejects_late_member(lent_library: Library, today: date) -> None:
    """A late member has to return the book first."""
    late_day = today + timedelta(days=LOAN_DAYS + 1)
    assert has_overdue_loan(lent_library, "m1", late_day)
    with pytest.raises(BorrowingDeniedError, match="overdue"):
        borrow_book(lent_library, "b1", "m1", late_day)


def test_loan_is_not_overdue_on_due_date(lent_library: Library, today: date) -> None:
    """The due date itself is still in time."""
    due_on = today + timedelta(days=LOAN_DAYS)
    assert not is_overdue(lent_library.loans[0], due_on)
    assert get_overdue_loans(lent_library, due_on + timedelta(days=1)) == lent_library.loans


@pytest.mark.parametrize(("days_late", "fine"), [(-1, 0), (0, 0), (3, 6), (100, MAX_FINE)])
def test_return_charges_late_days(
    lent_library: Library, book: Book, today: date, days_late: int, fine: int
) -> None:
    """The fine grows daily up to the maximum."""
    returned_on = today + timedelta(days=LOAN_DAYS + days_late)
    receipt = return_book(lent_library, "b1", "m1", returned_on)
    assert receipt.fine == fine
    assert count_available(receipt.library, book) == 1
    assert calculate_member_fines(receipt.library, "m1", returned_on) == fine


def test_return_rejects_book_not_held(library: Library, today: date) -> None:
    """Only a held book can be returned."""
    with pytest.raises(LoanNotFoundError):
        return_book(library, "b1", "m1", today)
