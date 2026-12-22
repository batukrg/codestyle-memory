from datetime import date
from pathlib import Path
from typing import Final

from spending.models import Expense, LoadReport
from spending.storage import append_expense, load_expenses, load_limits

LUNCH: Final = Expense(date(2026, 1, 5), 'food', 1250, "lunch, with tea")
BUS: Final = Expense(date(2026, 1, 6), "travel", 305)


def test_append_expense__survives_round_trip(tmp_path: Path) -> None:
    path = tmp_path / 'expenses.csv'
    assert append_expense(path, expense=LUNCH) == (2, None)
    assert append_expense(path, expense=BUS) == (1, None)
    assert load_expenses(path) == (LoadReport([LUNCH, BUS], []), None)


def test_append_expense__reports_missing_folder(tmp_path: Path) -> None:
    row_count, error = append_expense(tmp_path / "none" / 'expenses.csv', expense=BUS)
    assert row_count is None
    assert error.startswith("cannot write")


def test_load_expenses__treats_missing_file_as_empty(tmp_path: Path) -> None:
    assert load_expenses(tmp_path / "expenses.csv") == (LoadReport([], []), None)


def test_load_expenses__remembers_broken_lines(tmp_path: Path) -> None:
    path = tmp_path / "expenses.csv"
    append_expense(path, expense=BUS)
    with path.open('a') as file:
        file.write("2026-01-07,food\n2026-01-08,food,free,\n")
    assert load_expenses(path) == (LoadReport([BUS], [3, 4]), None)


def test_load_expenses__reports_unreadable_file(tmp_path: Path) -> None:
    report, error = load_expenses(tmp_path)
    assert report is None
    assert error.startswith('cannot read')


def test_load_limits__reads_cents(tmp_path: Path) -> None:
    path = tmp_path / 'budgets.csv'
    path.write_text("category,limit\nFood,200\ntravel,49.90\n")
    limit_cents_by_category, error = load_limits(path)
    assert error is None
    assert limit_cents_by_category == {'food': 20000, "travel": 4990}


def test_load_limits__rejects_bad_limit(tmp_path: Path) -> None:
    path = tmp_path / "budgets.csv"
    path.write_text('category,limit\nfood,lots\n')
    assert load_limits(path) == (None, 'invalid amount: lots')
