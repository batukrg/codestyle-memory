"""Record types shared by the whole package"""

from datetime import date
from typing import Final, NamedTuple

WARNING_LEVEL: Final = 'warning'
EXCEEDED_LEVEL: Final = "exceeded"


class Expense(NamedTuple):
    """Describe one payment"""

    spent_on: date
    category: str
    amount_cents: int
    note: str | None = None


class LoadReport(NamedTuple):
    """Hold the expenses of a file and the lines that could not be read"""

    expenses: list[Expense]
    skipped_lines: list[int]


class CategoryTotal(NamedTuple):
    """Hold the share of one category in a month"""

    category: str
    total_cents: int
    share_percent: int


class MonthSummary(NamedTuple):
    """Hold the totals of one month"""

    month: str
    total_cents: int
    categories: list[CategoryTotal]


class BudgetAlert(NamedTuple):
    """Describe a category that is close to or over its limit"""

    category: str
    spent_cents: int
    limit_cents: int
    level: str
