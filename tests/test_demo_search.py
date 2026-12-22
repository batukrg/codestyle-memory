import io
import sys

import pytest

import demo_search
from codestyle_memory import store as store_module
from codestyle_memory.config import Settings
from codestyle_memory.store import HabitStore
from helpers import FakeEmbedder, make_card

ERRORS = make_card("error_handling-001", "error_handling", "Print errors, return None.", "repo-b")
NAMING = make_card("naming-001", "naming", "Functions use camelCase names.", "repo-b")
OTHER = make_card("error_handling-001", "error_handling", "Raise errors, never print.", "repo-a")


@pytest.fixture
def settings(tmp_path, monkeypatch):
    """Point the script at an empty embedded database and a folder with three cards."""
    habits_dir = tmp_path / "habits"
    for card in (ERRORS, NAMING, OTHER):
        path = habits_dir / card.source_repo / f"{card.id}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(card.raw_text, encoding="utf-8")
    settings = Settings(
        _env_file=None, qdrant_url=None, qdrant_path=tmp_path / "db", habits_dir=habits_dir
    )
    monkeypatch.setattr(demo_search, "get_settings", lambda: settings)
    monkeypatch.setattr(store_module, "Embedder", lambda model_name: FakeEmbedder())
    return settings


def stored_cards(settings):
    store = HabitStore.from_settings(settings)
    try:
        return store.list_cards()
    finally:
        store.close()


def test_loads_the_cards_and_prints_results_of_one_repo(settings, capsys):
    assert demo_search.main(["print errors", "--repo", "repo-b"]) == 0

    output = capsys.readouterr().out
    assert "Loaded 3 habit cards" in output
    assert "1. Title of error_handling-001" in output
    assert "repo-b/error_handling-001" in output
    assert "Print errors, return None." in output
    assert "repo-a/" not in output
    assert len(stored_cards(settings)) == 3


def test_stored_cards_are_not_loaded_again(settings, capsys):
    demo_search.main(["errors"])
    (settings.habits_dir / "repo-b" / "naming-001.md").unlink()
    capsys.readouterr()

    assert demo_search.main(["errors", "--top-k", "1"]) == 0

    output = capsys.readouterr().out
    assert "Loaded" not in output
    assert "1. " in output
    assert "2. " not in output


def test_loads_a_repo_that_is_missing_from_a_filled_database(settings, capsys):
    store = HabitStore.from_settings(settings)
    store.upsert([OTHER])
    store.close()

    assert demo_search.main(["errors", "--repo", "repo-b"]) == 0

    assert "repo-b/error_handling-001" in capsys.readouterr().out


def test_unknown_repo_lists_the_known_ones(settings, capsys):
    assert demo_search.main(["errors", "--repo", "nope"]) == 1

    captured = capsys.readouterr()
    assert "no habit cards for repo 'nope'" in captured.err
    assert "repo-a, repo-b" in captured.err


def test_missing_habits_folder_is_reported(settings, capsys):
    settings.habits_dir = settings.habits_dir / "missing"

    assert demo_search.main(["errors"]) == 1

    assert "not a directory" in capsys.readouterr().err


def test_invalid_card_is_reported_but_does_not_stop_the_search(settings, capsys):
    (settings.habits_dir / "broken.md").write_text("no frontmatter", encoding="utf-8")

    assert demo_search.main(["errors"]) == 0

    assert "broken.md" in capsys.readouterr().err


def test_characters_the_console_cannot_show_do_not_crash(settings, monkeypatch):
    console = io.TextIOWrapper(io.BytesIO(), encoding="ascii")
    monkeypatch.setattr(sys, "stdout", console)

    assert demo_search.main(["naming ğ"]) == 0
