"""Monthly totals and their text output"""

from typing import Final

from spending.models import CategoryTotal, Expense, MonthSummary
from spending.parsing import CENTS_PER_UNIT, MONTH_LENGTH

FULL_PERCENT: Final = 100


def format_cents(amount_cents: int) -> str:
    """Write cents as a decimal amount"""
    return '{}.{:02d}'.format(*divmod(amount_cents, CENTS_PER_UNIT))


def filter_month(expenses: list[Expense], *, month: str) -> list[Expense]:
    """Keep the expenses of one month"""
    return [
        expense
        for expense in expenses
        if expense.spent_on.isoformat()[:MONTH_LENGTH] == month
    ]


def sum_by_category(expenses: list[Expense]) -> dict[str, int]:
    """Add up the expenses of each category"""
    cents_by_category = {}
    for expense in expenses:
        previous_cents = cents_by_category.get(expense.category, 0)
        cents_by_category[expense.category] = previous_cents + expense.amount_cents
    return cents_by_category


def summarize_month(expenses: list[Expense], *, month: str) -> MonthSummary:
    """Calculate the totals of one month"""
    selected = filter_month(expenses, month=month)
    cents_by_category = sum_by_category(selected)
    total_cents = sum(cents_by_category.values())
    categories = [
        CategoryTotal(
            category,
            cents_by_category[category],
            round(cents_by_category[category] * FULL_PERCENT / total_cents),
        )
        for category in sorted(cents_by_category)
    ]
    return MonthSummary(month, total_cents, categories)


def render_summary(summary: MonthSummary) -> list[str]:
    """Write a summary as text lines"""
    lines = ["{}: {}".format(summary.month, format_cents(summary.total_cents))]
    for entry in summary.categories:
        lines.append(
            '  {}: {} ({}%)'.format(
                entry.category,
                format_cents(entry.total_cents),
                entry.share_percent,
            )
        )
    return lines
