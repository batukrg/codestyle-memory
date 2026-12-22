from datetime import date
from typing import Optional

from pytest import mark

from spending.models import Expense
from spending.parsing import (
    build_expense,
    normalize_category,
    parse_cents,
    parse_day,
    parse_month,
)


@mark.parametrize(
    "text",
    ['12.50', " 12,5 ", "12.500"],
)
def test_parse_cents__accepts_dot_and_comma(text: str) -> None:
    assert parse_cents(text) == (1250, None)


@mark.parametrize(
    'text',
    ["", 'abc', "nan", '-5', "0", '1.234', "1,234.50", '1e999999999'],
)
def test_parse_cents__rejects_bad_amount(text: str) -> None:
    amount_cents, error = parse_cents(text)
    assert amount_cents is None
    assert error is not None


@mark.parametrize(
    ("text", 'expected'),
    [
        ('2026-01-31', date(2026, 1, 31)),
        ("2026-02-30", None),
        ('yesterday', None),
    ],
)
def test_parse_day__checks_calendar(text: str, *, expected: Optional[date]) -> None:
    day, error = parse_day(text)
    assert day == expected
    assert (error is None) == (expected is not None)


@mark.parametrize(
    ('text', "expected"),
    [
        ("2026-01", '2026-01'),
        ("2026-13", None),
        ('January', None),
    ],
)
def test_parse_month__checks_format(text: str, *, expected: str | None) -> None:
    month, error = parse_month(text)
    assert month == expected
    assert (error is None) == (expected is not None)


def test_normalize_category__cleans_spaces_and_case() -> None:
    assert normalize_category('  Eating   OUT ') == ("eating out", None)


def test_normalize_category__rejects_blank_name() -> None:
    assert normalize_category("  ") == (None, 'category is empty')


def test_build_expense__combines_parsed_fields() -> None:
    result = build_expense("2026-01-05", category_text='Food', amount_text="3.20")
    assert result == (Expense(date(2026, 1, 5), 'food', 320), None)


def test_build_expense__returns_first_error() -> None:
    result = build_expense('soon', category_text="", amount_text='x')
    assert result == (None, "invalid date: soon")
