"""Objective style metrics of a repository, collected without running its code."""

from pathlib import Path

from codestyle_memory.metrics.base import LanguageAnalyzer, RepoMetrics, find_source_files
from codestyle_memory.metrics.python_metrics import PythonAnalyzer

# To support another language, register its analyzer for the extensions it handles.
_ANALYZERS: dict[str, LanguageAnalyzer] = {".py": PythonAnalyzer()}


def analyze_repo(repo_path: Path) -> list[RepoMetrics]:
    """Measure every supported language found under ``repo_path``.

    Returns:
        One result per language; empty when there are no supported source files.

    Raises:
        NotADirectoryError: If ``repo_path`` does not exist or is not a folder.
    """
    if not repo_path.is_dir():
        raise NotADirectoryError(f"not a directory: {repo_path}")

    repo_path = repo_path.resolve()
    files_by_analyzer: dict[LanguageAnalyzer, list[Path]] = {}
    for path in find_source_files(repo_path, _ANALYZERS.keys()):
        files_by_analyzer.setdefault(_ANALYZERS[path.suffix], []).append(path)
    return [analyzer.analyze(repo_path, files) for analyzer, files in files_by_analyzer.items()]
