"""Command line interface"""

from argparse import ArgumentParser, Namespace
from datetime import date
from pathlib import Path
from sys import argv, exit
from typing import Final, Optional

from spending.budget import check_budgets, render_alert
from spending.parsing import MONTH_LENGTH, build_expense, parse_month
from spending.storage import append_expense, load_expenses, load_limits
from spending.summary import render_summary, summarize_month


def report_month(args: Namespace, *, month: str) -> tuple[list[str] | None, str | None]:
    """Collect the summary, alerts and skipped lines of a month"""
    report, error = load_expenses(args.file)
    if error is not None:
        return None, error
    limit_cents_by_category, error = load_limits(args.budgets)
    if error is not None:
        return None, error
    summary = summarize_month(report.expenses, month=month)
    alerts = check_budgets(summary, limit_cents_by_category=limit_cents_by_category)
    lines = render_summary(summary) + [render_alert(alert) for alert in alerts]
    if report.skipped_lines:
        lines.append('skipped lines: {}'.format(report.skipped_lines))
    return lines, None


def run_add(args: Namespace) -> tuple[Optional[list[str]], Optional[str]]:
    """Store an expense and show its month"""
    expense, error = build_expense(
        args.day,
        category_text=args.category,
        amount_text=args.amount_text,
        note=args.note,
    )
    if error is not None:
        return None, error
    month = expense.spent_on.isoformat()[:MONTH_LENGTH]
    _, error = report_month(args, month=month)
    if error is not None:
        return None, error
    _, error = append_expense(args.file, expense=expense)
    if error is not None:
        return None, error
    return report_month(args, month=month)


def run_summary(args: Namespace) -> tuple[list[str] | None, str | None]:
    """Show the totals of a month"""
    month, error = parse_month(args.month)
    if error is not None:
        return None, error
    return report_month(args, month=month)


HANDLER_BY_COMMAND: Final = {
    "add": run_add,
    'summary': run_summary,
}


def build_parser() -> ArgumentParser:
    """Define the commands and their options"""
    parser = ArgumentParser(prog="spending")
    parser.add_argument('--file', type=Path, default=Path("expenses.csv"))
    parser.add_argument(
        "--budgets",
        type=Path,
        default=Path('budgets.csv'),
        help="CSV file with a category and a limit column",
    )
    commands = parser.add_subparsers(dest='command', required=True)
    add = commands.add_parser("add")
    add.add_argument('category')
    add.add_argument("amount_text", metavar="amount")
    add.add_argument('--day', default=date.today().isoformat())
    add.add_argument("--note")
    summary = commands.add_parser('summary')
    summary.add_argument("month")
    return parser


def main(arguments: list[str]) -> tuple[Optional[str], Optional[str]]:
    """Run one command and return its output"""
    args = build_parser().parse_args(arguments)
    lines, error = HANDLER_BY_COMMAND[args.command](args)
    if error is not None:
        return None, 'error: {}'.format(error)
    return "\n".join(lines), None


if __name__ == "__main__":
    output, error = main(argv[1:])
    if error is None:
        print(output)
    exit(error)
