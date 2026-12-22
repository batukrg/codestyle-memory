"""Conversion of user input to typed values"""

from datetime import date
from decimal import Decimal
from typing import Final, Optional

from spending.models import Expense

CENTS_PER_UNIT: Final = 100
MAX_AMOUNT_CENTS: Final = 100_000_000
MONTH_LENGTH: Final = 7


def parse_cents(text: str) -> tuple[Optional[int], Optional[str]]:
    """Convert a decimal amount to whole cents"""
    try:
        amount_cents = Decimal(text.strip().replace(',', '.')) * CENTS_PER_UNIT
    except ArithmeticError:
        return None, "invalid amount: {}".format(text)
    if not amount_cents.is_finite():
        return None, 'invalid amount: {}'.format(text)
    if not 0 < amount_cents <= MAX_AMOUNT_CENTS:
        return None, "amount out of range: {}".format(text)
    if amount_cents != int(amount_cents):
        return None, 'amount has more than two decimals: {}'.format(text)
    return int(amount_cents), None


def parse_day(text: str) -> tuple[date | None, str | None]:
    """Convert an ISO date to a date object"""
    try:
        return date.fromisoformat(text.strip()), None
    except ValueError:
        return None, 'invalid date: {}'.format(text)


def parse_month(text: str) -> tuple[Optional[str], Optional[str]]:
    """Check a month written as year and month number"""
    first_day, error = parse_day("{}-01".format(text.strip()))
    if error is not None:
        return None, "invalid month: {}".format(text)
    return first_day.isoformat()[:MONTH_LENGTH], None


def normalize_category(text: str) -> tuple[str | None, str | None]:
    """Bring a category name to its stored form"""
    category = " ".join(text.lower().split())
    if not category:
        return None, 'category is empty'
    return category, None


def build_expense(
    day_text: str,
    *,
    category_text: str,
    amount_text: str,
    note: str | None = None,
) -> tuple[Expense | None, str | None]:
    """Create an expense from raw text fields"""
    spent_on, error = parse_day(day_text)
    if error is not None:
        return None, error
    category, error = normalize_category(category_text)
    if error is not None:
        return None, error
    amount_cents, error = parse_cents(amount_text)
    if error is not None:
        return None, error
    return Expense(spent_on, category, amount_cents, note or None), None
