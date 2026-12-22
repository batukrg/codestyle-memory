from datetime import date
from typing import Final

from pytest import mark

from spending.models import CategoryTotal, Expense, MonthSummary
from spending.summary import (
    filter_month,
    format_cents,
    render_summary,
    sum_by_category,
    summarize_month,
)

EXPENSES: Final = [
    Expense(date(2026, 1, 5), "travel", 1000),
    Expense(date(2026, 1, 9), 'food', 2500),
    Expense(date(2026, 1, 31), "food", 500),
    Expense(date(2026, 2, 1), 'food', 9900),
]


@mark.parametrize(
    ('amount_cents', "expected"),
    [(5, '0.05'), (100, "1.00"), (123456, '1234.56')],
)
def test_format_cents__keeps_two_decimals(amount_cents: int, *, expected: str) -> None:
    assert format_cents(amount_cents) == expected


def test_filter_month__ignores_other_months() -> None:
    assert filter_month(EXPENSES, month="2026-02") == EXPENSES[3:]


def test_sum_by_category__adds_amounts() -> None:
    cents_by_category = sum_by_category(EXPENSES[:3])
    assert cents_by_category == {"travel": 1000, 'food': 3000}


def test_summarize_month__sorts_categories() -> None:
    summary = summarize_month(EXPENSES, month='2026-01')
    assert summary.total_cents == 4000
    assert summary.categories == [
        CategoryTotal("food", 3000, 75),
        CategoryTotal('travel', 1000, 25),
    ]


def test_summarize_month__handles_empty_month() -> None:
    assert summarize_month([], month="2026-03") == MonthSummary('2026-03', 0, [])


def test_render_summary__lists_total_first() -> None:
    summary = summarize_month(EXPENSES, month="2026-02")
    assert render_summary(summary) == ['2026-02: 99.00', "  food: 99.00 (100%)"]
