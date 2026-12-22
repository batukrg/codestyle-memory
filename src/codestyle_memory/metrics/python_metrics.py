"""Style metrics for Python code, based on the standard `ast` and `tokenize` modules."""

import ast
import io
import re
import sys
import tokenize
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
    StringMetrics,
    TypeHintMetrics,
)

_TOP_LIBRARIES = 10

_STRING = re.compile(r"""[a-z]*('{3}|"{3}|'|")(.*)\1""", re.IGNORECASE | re.DOTALL)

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
    quotes: Counter[str] = field(default_factory=Counter)
    formatting: Counter[str] = field(default_factory=Counter)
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
                quotes = _string_quotes(source)
            except (SyntaxError, ValueError, OSError, tokenize.TokenError):
                unparsed.append(path.relative_to(repo_path).as_posix())
                continue
            tally.file_count += 1
            tally.code_lines += sum(1 for line in source.splitlines() if line.strip())
            _collect(tree, tally)
            tally.quotes.update(quotes)
            tally.formatting.update(_formatting_styles(tree))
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


def _string_quotes(source: bytes) -> list[str]:
    """Return the delimiter of each string literal, which `ast` does not keep.

    Left out are one-line literals that contain a quote character, because their content can
    dictate the delimiter, and literals nested in an f-string. Before Python 3.12 an f-string is a
    single token and its nested literals cannot be seen, so the result is the same on all versions.
    """
    delimiters: list[str] = []
    depth = 0
    literal = ""
    for token in tokenize.tokenize(io.BytesIO(source).readline):
        kind = tokenize.tok_name[token.type]
        # Python 3.12 splits f-strings into parts, and Python 3.14 template strings as well.
        if kind in {"FSTRING_START", "TSTRING_START"}:
            depth += 1
        if kind == "STRING" or depth:
            literal += token.string
        if kind in {"FSTRING_END", "TSTRING_END"}:
            depth -= 1
        if literal and not depth:
            if match := _STRING.fullmatch(literal):
                delimiter, content = match.groups()
                if len(delimiter) == 3 or not ("'" in content or '"' in content):
                    delimiters.append(delimiter)
            literal = ""
    return delimiters


def _formatting_styles(tree: ast.Module) -> list[str]:
    """Return how each formatted string literal is formatted.

    A format string kept in a variable is not counted: `ast` cannot tell ``template % value`` from
    arithmetic.
    """
    styles: list[str] = []
    format_specs: set[ast.expr] = set()
    for node in ast.walk(tree):  # visits a replacement field before its format specification
        match node:
            case ast.FormattedValue(format_spec=ast.JoinedStr() as spec):
                format_specs.add(spec)
            case ast.JoinedStr(values=values) if node not in format_specs:
                # Without a replacement field nothing is formatted.
                if any(isinstance(value, ast.FormattedValue) for value in values):
                    styles.append("f_string")
            case ast.BinOp(left=ast.Constant(value=str()), op=ast.Mod()):
                styles.append("percent")
            case ast.Call(func=ast.Attribute(value=ast.Constant(value=str()), attr="format")):
                styles.append("format_call")
    return styles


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
        strings=StringMetrics(
            double_quotes=_share(tally.quotes, '"', "'"),
            triple_double_quotes=_share(tally.quotes, '"""', "'''"),
            f_strings=_share(tally.formatting, "f_string", "percent", "format_call"),
            percent_formatting=_share(tally.formatting, "percent", "f_string", "format_call"),
            format_calls=_share(tally.formatting, "format_call", "f_string", "percent"),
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


def _share(counts: Counter[str], item: str, *others: str) -> Ratio:
    """Compare the count of one item with the count of it and its alternatives."""
    return Ratio(matched=counts[item], total=sum(counts[name] for name in (item, *others)))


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
