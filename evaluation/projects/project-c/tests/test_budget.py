from pytest import mark

from spending.budget import check_budgets, find_level, render_alert
from spending.models import (
    EXCEEDED_LEVEL,
    WARNING_LEVEL,
    BudgetAlert,
    CategoryTotal,
    MonthSummary,
)


@mark.parametrize(
    ("spent_cents", 'expected'),
    [
        (7999, None),
        (8000, WARNING_LEVEL),
        (10000, WARNING_LEVEL),
        (10001, EXCEEDED_LEVEL),
    ],
)
def test_find_level__uses_both_thresholds(
    spent_cents: int,
    *,
    expected: str | None,
) -> None:
    assert find_level(spent_cents, limit_cents=10000) == expected


def test_check_budgets__skips_categories_without_limit() -> None:
    totals = [CategoryTotal('food', 900, 90), CategoryTotal("gifts", 100, 10)]
    alerts = check_budgets(
        MonthSummary("2026-01", 1000, totals),
        limit_cents_by_category={'food': 500, "travel": 100},
    )
    assert alerts == [BudgetAlert('food', 900, 500, EXCEEDED_LEVEL)]


def test_render_alert__shows_amounts() -> None:
    alert = BudgetAlert("food", 900, 1000, WARNING_LEVEL)
    assert render_alert(alert) == 'close to budget: food (9.00 of 10.00)'
