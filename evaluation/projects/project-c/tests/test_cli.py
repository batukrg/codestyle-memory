from pathlib import Path
from typing import NamedTuple, Optional

from pytest import fixture

from spending.cli import main


class CliFiles(NamedTuple):
    expenses: Path
    budgets: Path


@fixture
def files(tmp_path: Path) -> CliFiles:
    return CliFiles(tmp_path / "expenses.csv", tmp_path / 'budgets.csv')


def run_cli(
    files: CliFiles,
    *,
    words: list[str],
) -> tuple[Optional[str], Optional[str]]:
    options = ['--file', str(files.expenses), "--budgets", str(files.budgets)]
    return main(options + words)


def test_main__adds_and_warns(files: CliFiles) -> None:
    files.budgets.write_text("category,limit\nfood,10\n")
    output, error = run_cli(
        files,
        words=["add", 'Food', "12.50", '--day', "2026-01-05"],
    )
    assert error is None
    assert output.splitlines() == [
        '2026-01: 12.50',
        "  food: 12.50 (100%)",
        'over budget: food (12.50 of 10.00)',
    ]


def test_main__mentions_skipped_lines(files: CliFiles) -> None:
    files.expenses.write_text('date,category,amount,note\nbroken\n')
    output, error = run_cli(files, words=['summary', "2026-01"])
    assert error is None
    assert 'skipped lines: [2]' in output


def test_main__returns_error(files: CliFiles) -> None:
    result = run_cli(files, words=["summary", '2026-99'])
    assert result == (None, "error: invalid month: 2026-99")


def test_main__stores_nothing_when_budgets_are_broken(files: CliFiles) -> None:
    files.budgets.write_text('category,limit\nfood,lots\n')
    result = run_cli(files, words=['add', "food", '5'])
    assert result == (None, "error: invalid amount: lots")
    assert not files.expenses.exists()
