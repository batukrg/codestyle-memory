"""Metric models and the parts shared by all language analyzers."""

import os
from collections.abc import Collection, Sequence
from fnmatch import fnmatchcase
from pathlib import Path
from typing import Literal, Protocol

from pydantic import BaseModel, ConfigDict, computed_field

_SKIPPED_DIRS = {"venv", "node_modules", "build", "dist"}
_TEST_DIRS = {"test", "tests"}

Scope = Literal["source", "tests"]


class _Metrics(BaseModel):
    """Base of all metric models."""

    model_config = ConfigDict(frozen=True)


class Ratio(_Metrics):
    """How many of the counted items have a property."""

    matched: int
    total: int

    @computed_field
    @property
    def ratio(self) -> float | None:
        """Share of matching items, or None when nothing was counted."""
        return round(self.matched / self.total, 3) if self.total else None


class NamingStats(_Metrics):
    """Share of each naming style, most common first; unused styles are left out."""

    total: int
    ratios: dict[str, float]


class NamingMetrics(_Metrics):
    """Naming styles per kind of identifier."""

    functions: NamingStats
    variables: NamingStats
    classes: NamingStats


class FunctionMetrics(_Metrics):
    """Function lengths in lines, from the signature to the last line of the body."""

    total: int
    average_length: float | None
    max_length: int | None


class TypeHintMetrics(_Metrics):
    """Annotated parameters and return values."""

    parameters: Ratio
    returns: Ratio


class DocstringMetrics(_Metrics):
    """Documented modules, classes and functions."""

    modules: Ratio
    classes: Ratio
    functions: Ratio


class ImportMetrics(_Metrics):
    """Import statement forms, and the most used libraries with the number of files using them."""

    from_imports: Ratio
    relative_imports: Ratio
    standard_library: dict[str, int]
    third_party: dict[str, int]


class StringMetrics(_Metrics):
    """Quote characters of string literals, and the ways values are put into strings."""

    double_quotes: Ratio
    """One-line literals in double quotes; those with a quote character inside are not counted."""
    triple_double_quotes: Ratio
    """Triple-quoted literals, docstrings included, that use double quotes."""
    f_strings: Ratio
    """Share of f-strings among all formatted literals; the next two share the same total."""
    percent_formatting: Ratio
    format_calls: Ratio


class ErrorHandlingMetrics(_Metrics):
    """Use of try blocks; density is per 1000 non-blank lines."""

    try_count: int
    try_per_kloc: float | None
    bare_except_count: int


class RepoMetrics(_Metrics):
    """All metrics of one language in a repository, for either its source or its test code."""

    language: str
    scope: Scope
    file_count: int
    """Files measured; those in ``unparsed_files`` are not included."""
    unparsed_files: list[str]
    code_lines: int
    """Non-blank lines, comments and docstrings included."""
    naming: NamingMetrics
    functions: FunctionMetrics
    type_hints: TypeHintMetrics
    docstrings: DocstringMetrics
    imports: ImportMetrics
    strings: StringMetrics
    error_handling: ErrorHandlingMetrics


class LanguageAnalyzer(Protocol):
    """Measures the source files of one language."""

    def analyze(
        self, repo_path: Path, files: Sequence[Path], *, scope: Scope, repo_files: Sequence[Path]
    ) -> RepoMetrics:
        """Return the combined metrics of ``files``, which all lie under ``repo_path``.

        Args:
            repo_path: Root folder of the repository.
            files: The files to measure.
            scope: Whether ``files`` are source or test code.
            repo_files: All files of the language, needed to tell the repository's own modules
                from installed libraries.
        """
        ...


def find_code_files(
    repo_path: Path, extensions: Collection[str], exclude: Sequence[str] = ()
) -> list[Path]:
    """Return files with the given extensions, sorted by path.

    Hidden folders, build output, installed dependencies and virtual environments are skipped,
    and so is everything that matches an ``exclude`` pattern. A pattern without a slash is compared
    with the name of every file and folder (``migrations``, ``*_pb2.py``); one with a slash is
    compared with the path from the repository root (``tests/fixtures``). Wildcards are those of
    `fnmatch`, so ``*`` also matches slashes.
    """
    patterns = [_normalize(pattern) for pattern in exclude]
    found: list[Path] = []
    for folder, subfolders, file_names in os.walk(repo_path):
        # Editing the list in place keeps os.walk out of the removed folders.
        subfolders[:] = [
            name
            for name in subfolders
            if not _is_skipped(path := Path(folder, name))
            and not _is_excluded(path.relative_to(repo_path), patterns)
        ]
        found.extend(
            path
            for name in file_names
            if (path := Path(folder, name)).suffix in extensions
            and not _is_excluded(path.relative_to(repo_path), patterns)
        )
    return sorted(found)


def is_test_file(path: Path) -> bool:
    """Tell whether a file is test code, from its path relative to the repository root."""
    return (
        not _TEST_DIRS.isdisjoint(path.parent.parts)
        or path.stem in {"conftest", "tests"}
        or path.stem.startswith("test_")
        or path.stem.endswith("_test")
    )


def _normalize(pattern: str) -> str:
    """Bring an exclude pattern to the form used by `_is_excluded`."""
    return pattern.replace("\\", "/").removeprefix("./").rstrip("/")


def _is_excluded(path: Path, patterns: Sequence[str]) -> bool:
    """Tell whether a path relative to the repository root matches one of the patterns."""
    relative = path.as_posix()
    return any(
        # The second form lets a leading "**/" match at the root as well.
        fnmatchcase(relative, pattern) or fnmatchcase(f"/{relative}", pattern)
        if "/" in pattern
        else fnmatchcase(path.name, pattern)
        for pattern in patterns
    )


def _is_skipped(folder: Path) -> bool:
    """Tell whether a folder holds code the developer did not write."""
    return (
        folder.name in _SKIPPED_DIRS
        or folder.name.startswith(".")
        or (folder / "pyvenv.cfg").exists()
    )
