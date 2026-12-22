from pathlib import Path

import pytest

from codestyle_memory.metrics import analyze_repo
from codestyle_memory.metrics.base import RepoMetrics
from codestyle_memory.metrics.python_metrics import naming_style

SAMPLE_REPO = Path(__file__).parent / "fixtures" / "sample_repo"


@pytest.fixture(scope="module")
def sample() -> RepoMetrics:
    [metrics] = analyze_repo(SAMPLE_REPO)
    return metrics


def analyze_source(tmp_path: Path, source: str) -> RepoMetrics:
    (tmp_path / "module.py").write_text(source, encoding="utf-8")
    [metrics] = analyze_repo(tmp_path)
    return metrics


# --- naming ------------------------------------------------------------------


@pytest.mark.parametrize(
    ("name", "style"),
    [
        ("load_user", "snake_case"),
        ("_load_user", "snake_case"),
        ("user", "single_word"),
        ("class_", "single_word"),
        ("loadUser", "camelCase"),
        ("UserStore", "PascalCase"),
        ("User", "PascalCase"),
        ("MAX_SIZE", "UPPER_CASE"),
        ("Load_User", "other"),
        ("değişken_adı", "snake_case"),
        ("_", None),
        ("__init__", None),
    ],
)
def test_naming_style(name, style):
    assert naming_style(name) == style


def test_function_names(sample):
    assert sample.naming.functions.total == 3
    assert sample.naming.functions.ratios == {"snake_case": 0.667, "camelCase": 0.333}


def test_class_names(sample):
    assert sample.naming.classes.total == 3
    assert sample.naming.classes.ratios == {"PascalCase": 0.667, "snake_case": 0.333}


def test_variable_names_include_parameters_and_self_attributes(sample):
    assert sample.naming.variables.total == 9
    assert sample.naming.variables.ratios == {
        "single_word": 0.444,
        "snake_case": 0.222,
        "camelCase": 0.222,
        "UPPER_CASE": 0.111,
    }


def test_repeated_variable_counts_once_per_file(tmp_path):
    metrics = analyze_source(tmp_path, "my_total = 0\nmy_total = 1\nother.fooBar = 2\n")

    assert metrics.naming.variables.total == 1


def test_equally_common_styles_have_a_stable_order(tmp_path):
    metrics = analyze_source(tmp_path, "def get_user(): ...\ndef getUser(): ...\n")

    assert list(metrics.naming.functions.ratios) == ["camelCase", "snake_case"]


# --- functions, type hints, docstrings ---------------------------------------


def test_function_length(sample):
    assert sample.functions.total == 4
    assert sample.functions.average_length == 4.0
    assert sample.functions.max_length == 6


def test_type_hints_ignore_self_and_count_star_args(sample):
    hints = sample.type_hints

    assert (hints.parameters.matched, hints.parameters.total) == (2, 7)
    assert hints.parameters.ratio == 0.286
    assert (hints.returns.matched, hints.returns.total) == (2, 4)


def test_docstrings_ignore_empty_modules(sample):
    docs = sample.docstrings

    assert (docs.modules.matched, docs.modules.total) == (1, 2)
    assert (docs.classes.matched, docs.classes.total) == (1, 3)
    assert (docs.functions.matched, docs.functions.total) == (1, 4)


# --- imports -----------------------------------------------------------------


def test_import_forms(sample):
    imports = sample.imports

    assert (imports.from_imports.matched, imports.from_imports.total) == (3, 8)
    assert (imports.relative_imports.matched, imports.relative_imports.total) == (1, 8)


def test_libraries_are_ranked_by_file_count_without_own_package(sample):
    assert list(sample.imports.standard_library.items()) == [("json", 2), ("os", 1), ("pathlib", 1)]
    assert list(sample.imports.third_party.items()) == [("requests", 2), ("yaml", 1)]


def test_neighbour_script_is_not_a_third_party_library(tmp_path):
    scripts = tmp_path / "tools" / "scripts"
    scripts.mkdir(parents=True)
    (scripts / "helpers.py").write_text("X = 1\n")
    (scripts / "run.py").write_text("import helpers\n")

    [metrics] = analyze_repo(tmp_path)

    assert metrics.imports.third_party == {}


def test_own_package_is_recognised_when_analyzing_its_folder_directly():
    [metrics] = analyze_repo(SAMPLE_REPO / "src" / "shop")

    assert "shop" not in metrics.imports.third_party


# --- error handling ----------------------------------------------------------


def test_bare_excepts(sample):
    assert sample.error_handling.try_count == 2
    assert sample.error_handling.bare_except_count == 1


def test_try_density_ignores_blank_lines(tmp_path):
    metrics = analyze_source(tmp_path, "try:\n    run()\n\n\nexcept ValueError:\n    pass\n")

    assert metrics.code_lines == 4
    assert metrics.error_handling.try_per_kloc == 250.0


# --- repository walking ------------------------------------------------------


def test_syntax_error_is_reported_and_not_fatal(sample):
    assert sample.file_count == 3
    assert sample.unparsed_files == ["src/shop/broken.py"]


@pytest.mark.parametrize("folder", [".venv", "venv", "node_modules", ".git", "build", "dist"])
def test_generated_and_dependency_folders_are_skipped(tmp_path, folder):
    (tmp_path / folder / "deep").mkdir(parents=True)
    (tmp_path / folder / "deep" / "lib.py").write_text("x = 1\n")

    assert analyze_repo(tmp_path) == []


def test_virtual_environment_with_custom_name_is_skipped(tmp_path):
    (tmp_path / "my_env").mkdir()
    (tmp_path / "my_env" / "pyvenv.cfg").write_text("")
    (tmp_path / "my_env" / "lib.py").write_text("x = 1\n")

    assert analyze_repo(tmp_path) == []


def test_repo_located_under_a_skipped_name_is_analyzed(tmp_path):
    repo = tmp_path / "build" / "repo"
    repo.mkdir(parents=True)

    assert analyze_source(repo, "x = 1\n").file_count == 1


def test_missing_folder_raises(tmp_path):
    with pytest.raises(NotADirectoryError):
        analyze_repo(tmp_path / "missing")


def test_nothing_to_measure_gives_none_ratios(tmp_path):
    metrics = analyze_source(tmp_path, "")

    assert metrics.type_hints.parameters.ratio is None
    assert metrics.functions.average_length is None
    assert metrics.error_handling.try_per_kloc is None


def test_metrics_serialize_to_json_with_ratios(sample):
    data = sample.model_dump(mode="json")

    assert data["language"] == "python"
    assert data["type_hints"]["returns"] == {"matched": 2, "total": 4, "ratio": 0.5}
