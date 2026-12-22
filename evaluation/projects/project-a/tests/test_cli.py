"""Tests of the command line."""

from pathlib import Path

import pytest

from cli import main


def test_commands_share_the_file(library_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """A book can be lent and returned late across runs."""
    file_option = f"--file={library_path}"
    assert main([file_option, "add-book", "b1", "Dune", "Frank Herbert", "1"]) == 0
    assert main([file_option, "add-member", "m1", "Ada"]) == 0
    assert main([file_option, "--date=2026-03-01", "borrow", "b1", "m1"]) == 0
    assert main([file_option, "books"]) == 0
    assert "0/1 available" in capsys.readouterr().out
    assert main([file_option, "--date=2026-03-17", "overdue"]) == 0
    assert "due 2026-03-15, fine 4" in capsys.readouterr().out
    assert main([file_option, "--date=2026-03-17", "return", "b1", "m1"]) == 0
    assert main([file_option, "fines", "m1"]) == 0
    assert "m1 owes 4" in capsys.readouterr().out


@pytest.mark.parametrize(
    "arguments",
    [
        ["borrow", "b1", "m1"],
        ["--date=soon", "books"],
        ["add-book", "b1", "Dune", "Frank Herbert", "many"],
    ],
)
def test_failed_command_reports_error(
    library_path: Path, capsys: pytest.CaptureFixture[str], arguments: list[str]
) -> None:
    """A refused command changes nothing."""
    assert main([f"--file={library_path}", *arguments]) == 1
    assert "Error:" in capsys.readouterr().err
    assert not library_path.exists()
