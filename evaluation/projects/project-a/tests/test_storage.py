"""Tests of the library file."""

from datetime import date
from pathlib import Path

import pytest

from errors import StorageError
from lending import return_book
from models import Library
from storage import load_library, save_library


def test_load_without_file_gives_empty_library(library_path: Path) -> None:
    """A missing file means a new library."""
    assert load_library(library_path) == Library()


def test_saved_library_can_be_loaded(
    lent_library: Library, library_path: Path, today: date
) -> None:
    """Open and closed loans survive a round trip."""
    returned = return_book(lent_library, "b1", "m1", today).library
    for library in (lent_library, returned):
        save_library(library, library_path)
        assert load_library(library_path) == library


@pytest.mark.parametrize("content", ["{broken", "[]", "{}"])
def test_load_rejects_damaged_file(tmp_path: Path, content: str) -> None:
    """A damaged file is not treated as empty."""
    damaged_path = tmp_path / "library.json"
    damaged_path.write_text(content, encoding="utf-8")
    with pytest.raises(StorageError):
        load_library(damaged_path)


def test_save_rejects_folder_as_target(library: Library, tmp_path: Path) -> None:
    """A folder cannot be replaced by the library file."""
    with pytest.raises(StorageError):
        save_library(library, tmp_path)
