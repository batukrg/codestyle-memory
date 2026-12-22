"""Style metrics for Python code, based on the standard `ast` module."""

import ast
import sys
import warnings
from collections import Counter
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from codestyle_memory.metrics.base import (
    DocstringMetrics,
    ErrorHandlingMetrics,
    FunctionMetrics,
    ImportMetrics,
    NamingMetrics,
    NamingStats,
    Ratio,
    RepoMetrics,
    Scope,
    TypeHintMetrics,
)

_TOP_LIBRARIES = 10

_Function = ast.FunctionDef | ast.AsyncFunctionDef
_Import = ast.Import | ast.ImportFrom


@dataclass
class _Tally:
    """Everything collected from the measured files."""

    file_count: int = 0
    code_lines: int = 0
    modules: list[ast.Module] = field(default_factory=list)
    classes: list[ast.ClassDef] = field(default_factory=list)
    functions: list[_Function] = field(default_factory=list)
    imports: list[_Import] = field(default_factory=list)
    variable_names: list[str] = field(default_factory=list)
    libraries: Counter[str] = field(default_factory=Counter)
    try_count: int = 0
    bare_except_count: int = 0


class PythonAnalyzer:
    """Measures ``.py`` files."""

    def analyze(
        self, repo_path: Path, files: Sequence[Path], *, scope: Scope, repo_files: Sequence[Path]
    ) -> RepoMetrics:
        """Return the combined metrics of ``files``; files that do not parse are only listed."""
        tally = _Tally()
        unparsed: list[str] = []
        own_modules = _own_modules(repo_path, repo_files)
        for path in files:
            try:
                source = path.read_bytes()
                tree = _parse(source)
            except (SyntaxError, ValueError, OSError):
                unparsed.append(path.relative_to(repo_path).as_posix())
                continue
            tally.file_count += 1
            tally.code_lines += sum(1 for line in source.splitlines() if line.strip())
            _collect(tree, tally)
            tally.libraries.update(
                name
                for name in _imported_modules(tree)
                if name not in own_modules and not _is_neighbour(name, path)
            )
        return _summarize(tally, unparsed, scope)


def naming_style(name: str) -> str | None:
    """Classify an identifier, ignoring leading and trailing underscores.

    A lowercase name without underscores is ``single_word``: it fits both snake_case and
    camelCase, so it says nothing about the developer's preference.

    Returns:
        The style, or None for ``_`` and for ``__dunder__`` names, which Python dictates.
    """
    core = name.strip("_")
    if not core or (name.startswith("__") and name.endswith("__")):
        return None
    if core.islower():
        return "snake_case" if "_" in core else "single_word"
    if core.isupper():
        return "UPPER_CASE"
    if "_" in core:
        return "other"
    return "PascalCase" if core[0].isupper() else "camelCase"


def _parse(source: bytes) -> ast.Module:
    """Parse a file; bytes let Python honor its BOM or encoding comment."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")  # e.g. invalid escape sequences in the analyzed code
        return ast.parse(source)


def _collect(tree: ast.Module, tally: _Tally) -> None:
    """Add the contents of one file to the tally."""
    if tree.body:
        tally.modules.append(tree)
    variables: set[str] = set()
    for node in ast.walk(tree):
        match node:
            case ast.FunctionDef() | ast.AsyncFunctionDef():
                tally.functions.append(node)
                variables.update(arg.arg for arg in _parameters(node))
            case ast.ClassDef():
                tally.classes.append(node)
            case ast.Import() | ast.ImportFrom():
                tally.imports.append(node)
            case ast.Try() | ast.TryStar():
                tally.try_count += 1
            case ast.ExceptHandler(type=None):
                tally.bare_except_count += 1
            case ast.Name(id=name, ctx=ast.Store()):
                variables.add(name)
            # Attributes of other objects are named by someone else.
            case ast.Attribute(value=ast.Name(id="self" | "cls"), attr=name, ctx=ast.Store()):
                variables.add(name)
    # Once per file, so a variable that is assigned often does not dominate the ratios.
    tally.variable_names.extend(variables)


def _parameters(function: _Function) -> list[ast.arg]:
    """Return the parameters of a function, without a leading ``self`` or ``cls``."""
    args = function.args
    positional = [*args.posonlyargs, *args.args]
    if positional and positional[0].arg in {"self", "cls"}:
        positional = positional[1:]
    starred = [arg for arg in (args.vararg, args.kwarg) if arg is not None]
    return [*positional, *args.kwonlyargs, *starred]


def _imported_modules(tree: ast.Module) -> set[str]:
    """Return the top-level names of absolutely imported modules, e.g. ``os`` for ``os.path``."""
    modules: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            modules.add(node.module)
    return {name.partition(".")[0] for name in modules}


def _own_modules(repo_path: Path, files: Iterable[Path]) -> set[str]:
    """Return the top-level names under which the repository's own code can be imported."""
    names: set[str] = set()
    for path in files:
        parts = path.relative_to(repo_path).with_suffix("").parts
        names.add(parts[0])
        if parts[0] == "src" and len(parts) > 1:
            names.add(parts[1])
        # Packages nested elsewhere (e.g. backend/app), or the analyzed folder itself.
        folder = path.parent
        while (folder / "__init__.py").exists():
            if not (folder.parent / "__init__.py").exists():
                names.add(folder.name)
            folder = folder.parent
    return names


def _is_neighbour(module: str, importer: Path) -> bool:
    """Tell whether a script imports another file or folder lying next to it."""
    folder = importer.parent
    if (folder / "__init__.py").exists():
        return False  # inside a package, neighbours need a relative or full import
    return (folder / f"{module}.py").exists() or (folder / module).is_dir()


def _summarize(tally: _Tally, unparsed: list[str], scope: Scope) -> RepoMetrics:
    """Turn the collected nodes and counts into metrics."""
    lengths = [node.end_lineno - node.lineno + 1 for node in tally.functions]
    parameters = [arg for node in tally.functions for arg in _parameters(node)]
    return RepoMetrics(
        language="python",
        scope=scope,
        file_count=tally.file_count,
        unparsed_files=unparsed,
        code_lines=tally.code_lines,
        naming=NamingMetrics(
            functions=_naming_stats(node.name for node in tally.functions),
            variables=_naming_stats(tally.variable_names),
            classes=_naming_stats(node.name for node in tally.classes),
        ),
        functions=FunctionMetrics(
            total=len(lengths),
            average_length=round(sum(lengths) / len(lengths), 1) if lengths else None,
            max_length=max(lengths, default=None),
        ),
        type_hints=TypeHintMetrics(
            parameters=_ratio(arg.annotation is not None for arg in parameters),
            returns=_ratio(node.returns is not None for node in tally.functions),
        ),
        docstrings=DocstringMetrics(
            modules=_docstring_ratio(tally.modules),
            classes=_docstring_ratio(tally.classes),
            functions=_docstring_ratio(tally.functions),
        ),
        imports=ImportMetrics(
            from_imports=_ratio(isinstance(node, ast.ImportFrom) for node in tally.imports),
            relative_imports=_ratio(
                isinstance(node, ast.ImportFrom) and node.level > 0 for node in tally.imports
            ),
            standard_library=_top_libraries(tally.libraries, standard=True),
            third_party=_top_libraries(tally.libraries, standard=False),
        ),
        error_handling=ErrorHandlingMetrics(
            try_count=tally.try_count,
            try_per_kloc=(
                round(tally.try_count / tally.code_lines * 1000, 1) if tally.code_lines else None
            ),
            bare_except_count=tally.bare_except_count,
        ),
    )


def _ratio(flags: Iterable[bool]) -> Ratio:
    """Count the true values."""
    values = list(flags)
    return Ratio(matched=sum(values), total=len(values))


def _docstring_ratio(nodes: Sequence[ast.Module | ast.ClassDef | _Function]) -> Ratio:
    """Count the nodes that have a docstring."""
    return _ratio(ast.get_docstring(node) is not None for node in nodes)


def _naming_stats(names: Iterable[str]) -> NamingStats:
    """Return the share of each naming style."""
    styles = Counter(style for name in names if (style := naming_style(name)))
    total = styles.total()
    return NamingStats(
        total=total,
        ratios={style: round(count / total, 3) for style, count in _ranked(styles)},
    )


def _top_libraries(libraries: Counter[str], *, standard: bool) -> dict[str, int]:
    """Return the libraries used in most files, either standard or third-party ones."""
    selected = [
        (name, count)
        for name, count in _ranked(libraries)
        if (name in sys.stdlib_module_names) is standard
    ]
    return dict(selected[:_TOP_LIBRARIES])


def _ranked(counts: Counter[str]) -> list[tuple[str, int]]:
    """Return the most common items first; ties are sorted by name to keep the output stable."""
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))
