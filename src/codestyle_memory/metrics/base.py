"""Metric models and the parts shared by all language analyzers."""

import os
from collections.abc import Collection, Sequence
from pathlib import Path
from typing import Protocol

from pydantic import BaseModel, ConfigDict, computed_field

_SKIPPED_DIRS = {"venv", "node_modules", "build", "dist"}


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


class ErrorHandlingMetrics(_Metrics):
    """Use of try blocks; density is per 1000 non-blank lines."""

    try_count: int
    try_per_kloc: float | None
    bare_except_count: int


class RepoMetrics(_Metrics):
    """All metrics of one language in a repository."""

    language: str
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
    error_handling: ErrorHandlingMetrics


class LanguageAnalyzer(Protocol):
    """Measures the source files of one language."""

    def analyze(self, repo_path: Path, files: Sequence[Path]) -> RepoMetrics:
        """Return the combined metrics of ``files``, which all lie under ``repo_path``."""
        ...


def find_source_files(repo_path: Path, extensions: Collection[str]) -> list[Path]:
    """Return files with the given extensions, sorted by path.

    Hidden folders, build output, installed dependencies and virtual environments are skipped.
    """
    found: list[Path] = []
    for folder, subfolders, file_names in os.walk(repo_path):
        # Editing the list in place keeps os.walk out of the removed folders.
        subfolders[:] = [name for name in subfolders if not _is_skipped(Path(folder, name))]
        found.extend(Path(folder, name) for name in file_names if Path(name).suffix in extensions)
    return sorted(found)


def _is_skipped(folder: Path) -> bool:
    """Tell whether a folder holds code the developer did not write."""
    return (
        folder.name in _SKIPPED_DIRS
        or folder.name.startswith(".")
        or (folder / "pyvenv.cfg").exists()
    )
