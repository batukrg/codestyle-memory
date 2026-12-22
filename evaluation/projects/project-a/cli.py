"""Command line of the library."""

import sys
from argparse import ArgumentParser, Namespace
from datetime import date
from pathlib import Path

from catalog import add_book, add_member
from errors import InvalidValueError, LibraryError
from lending import (
    borrow_book,
    calculate_fine,
    calculate_member_fines,
    count_available,
    get_overdue_loans,
    return_book,
)
from models import Book, Library, Member
from storage import load_library, save_library


def _parse_date(text: str | None) -> date:
    if text is None:
        return date.today()
    try:
        return date.fromisoformat(text)
    except ValueError as error:
        raise InvalidValueError(f"{text} is not a valid date") from error


def _parse_copies(text: str) -> int:
    try:
        return int(text)
    except ValueError as error:
        raise InvalidValueError(f"{text} is not a valid number of copies") from error


def _format_books(library: Library) -> str:
    if not library.books:
        return "No books"
    return "\n".join(
        f"{book.book_id}: {book.title} by {book.author}, "
        f"{count_available(library, book)}/{book.copies} available"
        for book in library.books
    )


def _format_overdue(library: Library, today: date) -> str:
    loans = get_overdue_loans(library, today)
    if not loans:
        return "No overdue loans"
    return "\n".join(
        f"{loan.member_id} holds {loan.book_id}, due {loan.due_on}, "
        f"fine {calculate_fine(loan, today)}"
        for loan in loans
    )


def _build_parser() -> ArgumentParser:
    parser = ArgumentParser(prog="library")
    parser.add_argument("--file", default="library.json")
    parser.add_argument("--date")
    commands = parser.add_subparsers(dest="command", required=True)
    arguments_by_command = {
        "add-book": ("book_id", "title", "author", "copies"),
        "add-member": ("member_id", "name"),
        "borrow": ("book_id", "member_id"),
        "return": ("book_id", "member_id"),
        "fines": ("member_id",),
        "books": (),
        "overdue": (),
    }
    for command, arguments in arguments_by_command.items():
        command_parser = commands.add_parser(command)
        for argument in arguments:
            command_parser.add_argument(argument)
    return parser


def _run_command(library: Library, options: Namespace, today: date) -> tuple[Library, str]:
    if options.command == "add-book":
        copies = _parse_copies(options.copies)
        book = Book(options.book_id, options.title, options.author, copies)
        return add_book(library, book), f"Added book {book.book_id}"
    if options.command == "add-member":
        member = Member(options.member_id, options.name)
        return add_member(library, member), f"Added member {member.member_id}"
    if options.command == "borrow":
        updated = borrow_book(library, options.book_id, options.member_id, today)
        return updated, f"{options.member_id} borrowed {options.book_id}"
    if options.command == "return":
        receipt = return_book(library, options.book_id, options.member_id, today)
        return receipt.library, f"{options.member_id} returned {options.book_id}, fine {receipt.fine}"
    if options.command == "fines":
        total = calculate_member_fines(library, options.member_id, today)
        return library, f"{options.member_id} owes {total}"
    if options.command == "overdue":
        return library, _format_overdue(library, today)
    return library, _format_books(library)


def main(arguments: list[str] | None = None) -> int:
    """Run one library command.

    Args:
        arguments: Command line arguments, the ones of the process by default.

    Returns:
        The exit code, zero on success.
    """
    options = _build_parser().parse_args(arguments)
    path = Path(options.file)
    try:
        library, message = _run_command(load_library(path), options, _parse_date(options.date))
        save_library(library, path)
    except LibraryError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    print(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
