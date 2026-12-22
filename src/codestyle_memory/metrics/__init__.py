"""Objective style metrics of a repository, collected without running its code."""

from collections.abc import Sequence
from pathlib import Path

from codestyle_memory.metrics.base import (
    LanguageAnalyzer,
    RepoMetrics,
    find_code_files,
    is_test_file,
)
from codestyle_memory.metrics.python_metrics import PythonAnalyzer

# To support another language, register its analyzer for the extensions it handles.
_ANALYZERS: dict[str, LanguageAnalyzer] = {".py": PythonAnalyzer()}


def analyze_repo(repo_path: Path, exclude: Sequence[str] = ()) -> list[RepoMetrics]:
    """Measure every supported language found under ``repo_path``.

    Source code and test code are measured separately: tests usually follow looser rules (e.g. no
    type hints) and would hide the style of the real code.

    Args:
        repo_path: Root folder of the repository.
        exclude: Files and folders to leave out; see `find_code_files` for the pattern rules.

    Returns:
        One result per language and scope, source before tests; scopes without files are left out.

    Raises:
        NotADirectoryError: If ``repo_path`` does not exist or is not a folder.
    """
    if not repo_path.is_dir():
        raise NotADirectoryError(f"not a directory: {repo_path}")

    repo_path = repo_path.resolve()
    files_by_analyzer: dict[LanguageAnalyzer, list[Path]] = {}
    for path in find_code_files(repo_path, _ANALYZERS.keys(), exclude):
        files_by_analyzer.setdefault(_ANALYZERS[path.suffix], []).append(path)

    results: list[RepoMetrics] = []
    for analyzer, files in files_by_analyzer.items():
        source: list[Path] = []
        tests: list[Path] = []
        for path in files:
            (tests if is_test_file(path.relative_to(repo_path)) else source).append(path)
        if source:
            results.append(analyzer.analyze(repo_path, source, scope="source", repo_files=files))
        if tests:
            results.append(analyzer.analyze(repo_path, tests, scope="tests", repo_files=files))
    return results
