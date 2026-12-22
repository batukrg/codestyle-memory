"""Budget limits and the alerts they cause"""

from typing import Final

from spending.models import (
    EXCEEDED_LEVEL,
    WARNING_LEVEL,
    BudgetAlert,
    MonthSummary,
)
from spending.summary import FULL_PERCENT, format_cents

WARNING_PERCENT: Final = 80
TEMPLATE_BY_LEVEL: Final = {
    WARNING_LEVEL: 'close to budget: {} ({} of {})',
    EXCEEDED_LEVEL: "over budget: {} ({} of {})",
}


def find_level(spent_cents: int, *, limit_cents: int) -> str | None:
    """Decide how serious the spending of a category is"""
    if spent_cents > limit_cents:
        return EXCEEDED_LEVEL
    if spent_cents * FULL_PERCENT >= limit_cents * WARNING_PERCENT:
        return WARNING_LEVEL
    return None


def check_budgets(
    summary: MonthSummary,
    *,
    limit_cents_by_category: dict[str, int],
) -> list[BudgetAlert]:
    """List the categories that need attention"""
    alerts = []
    for entry in summary.categories:
        limit_cents = limit_cents_by_category.get(entry.category)
        if limit_cents is None:
            continue
        level = find_level(entry.total_cents, limit_cents=limit_cents)
        if level is not None:
            alerts.append(
                BudgetAlert(entry.category, entry.total_cents, limit_cents, level)
            )
    return alerts


def render_alert(alert: BudgetAlert) -> str:
    """Write an alert as one text line"""
    return TEMPLATE_BY_LEVEL[alert.level].format(
        alert.category,
        format_cents(alert.spent_cents),
        format_cents(alert.limit_cents),
    )
