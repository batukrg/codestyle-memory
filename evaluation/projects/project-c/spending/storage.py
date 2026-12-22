"""CSV files for expenses and budgets"""

from csv import Error as CsvError
from csv import reader, writer
from pathlib import Path
from typing import Final, Optional

from spending.models import Expense, LoadReport
from spending.parsing import build_expense, normalize_category, parse_cents
from spending.summary import format_cents

EXPENSE_HEADER: Final = ['date', "category", 'amount', "note"]
BUDGET_HEADER: Final = ["category", 'limit']
ENCODING: Final = 'utf-8'


def read_rows(path: Path) -> tuple[Optional[list[list[str]]], Optional[str]]:
    """Read all data rows below the header"""
    if not path.exists():
        return [], None
    try:
        with path.open(encoding=ENCODING, newline="") as file:
            return list(reader(file))[1:], None
    except (OSError, ValueError, CsvError) as problem:
        return None, "cannot read {}: {}".format(path, problem)


def expense_to_row(expense: Expense) -> list[str]:
    """Convert an expense to its CSV fields"""
    return [
        expense.spent_on.isoformat(),
        expense.category,
        format_cents(expense.amount_cents),
        expense.note or "",
    ]


def load_expenses(path: Path) -> tuple[Optional[LoadReport], Optional[str]]:
    """Load the valid expenses and remember the broken lines"""
    rows, error = read_rows(path)
    if error is not None:
        return None, error
    report = LoadReport([], [])
    for line_number, row in enumerate(rows, start=2):
        if len(row) != len(EXPENSE_HEADER):
            report.skipped_lines.append(line_number)
            continue
        expense, error = build_expense(
            row[0],
            category_text=row[1],
            amount_text=row[2],
            note=row[3],
        )
        if error is not None:
            report.skipped_lines.append(line_number)
            continue
        report.expenses.append(expense)
    return report, None


def append_expense(path: Path, *, expense: Expense) -> tuple[int | None, str | None]:
    """Add one expense to the end of the file and return the number of new rows"""
    rows = [expense_to_row(expense)]
    if not path.exists() or path.stat().st_size == 0:
        rows.insert(0, EXPENSE_HEADER)
    try:
        with path.open('a', encoding=ENCODING, newline="") as file:
            writer(file).writerows(rows)
    except OSError as problem:
        return None, 'cannot write {}: {}'.format(path, problem)
    return len(rows), None


def load_limits(path: Path) -> tuple[Optional[dict[str, int]], Optional[str]]:
    """Load the budget limit of each category"""
    rows, error = read_rows(path)
    if error is not None:
        return None, error
    limit_cents_by_category = {}
    for row in rows:
        if len(row) != len(BUDGET_HEADER):
            return None, "invalid budget row: {}".format(row)
        category, error = normalize_category(row[0])
        if error is not None:
            return None, error
        limit_cents, error = parse_cents(row[1])
        if error is not None:
            return None, error
        limit_cents_by_category[category] = limit_cents
    return limit_cents_by_category, None
