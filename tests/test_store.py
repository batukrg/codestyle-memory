import re
import zlib

import pytest
from qdrant_client import QdrantClient

from codestyle_memory import store as store_module
from codestyle_memory.config import Settings
from codestyle_memory.embedding import Embedder
from codestyle_memory.models import Category
from codestyle_memory.parser import parse_card
from codestyle_memory.store import HabitStore


class FakeEmbedder:
    """Deterministic bag-of-words vectors: texts sharing words are similar."""

    def __init__(self, dim=256):
        self.dim = dim

    def embed(self, texts):
        return [self.embed_query(text) for text in texts]

    def embed_query(self, query):
        vector = [0.0] * self.dim
        for word in re.findall(r"\w+", query.lower()):
            vector[zlib.crc32(word.encode()) % self.dim] += 1.0
        return vector


def make_card(card_id="naming-001", category="naming", rule="Use snake_case.", repo="my-repo"):
    return parse_card(
        f"---\nid: {card_id}\ncategory: {category}\ntitle: Title of {card_id}\n"
        f"confidence: 0.8\nevidence_count: 12\nsource_repo: {repo}\n---\n## Rule\n{rule}\n"
    )


NAMING = make_card("naming-001", "naming", "Functions use snake_case names.")
ERRORS = make_card("error_handling-001", "error_handling", "Catch specific exceptions, never bare.")
TESTING = make_card("testing-001", "testing", "Write pytest functions with plain asserts.", "other")


@pytest.fixture
def store():
    return HabitStore(QdrantClient(":memory:"), FakeEmbedder(), "habits")


@pytest.fixture
def filled_store(store):
    store.upsert([TESTING, NAMING, ERRORS])
    return store


# --- upsert and list_cards ---------------------------------------------------


def test_new_store_is_empty_and_searchable(store):
    assert store.list_cards() == []
    assert store.search("anything") == []


def test_cards_round_trip_sorted_by_id(filled_store):
    assert filled_store.list_cards() == [ERRORS, NAMING, TESTING]


def test_upserting_same_id_updates_the_card(store):
    store.upsert([NAMING])
    changed = make_card("naming-001", "naming", "Functions use camelCase names.")

    store.upsert([changed])

    assert store.list_cards() == [changed]


def test_upserting_nothing_is_allowed(store):
    store.upsert([])

    assert store.list_cards() == []


def test_list_filters_by_category(filled_store):
    assert filled_store.list_cards(category=Category.NAMING) == [NAMING]


def test_list_filters_by_repo(filled_store):
    assert filled_store.list_cards(repo="my-repo") == [ERRORS, NAMING]


def test_list_combines_filters(filled_store):
    assert filled_store.list_cards(category=Category.TESTING, repo="my-repo") == []


def test_list_reads_every_page(store, monkeypatch):
    monkeypatch.setattr(store_module, "_PAGE_SIZE", 2)
    cards = [make_card(f"naming-{number:03}") for number in range(5)]
    store.upsert(cards)

    assert store.list_cards() == cards


# --- search ------------------------------------------------------------------


def test_search_ranks_best_match_first(filled_store):
    results = filled_store.search("catch specific exceptions")

    assert results[0].card == ERRORS
    assert len(results) == 3
    assert results[0].score > results[1].score


def test_search_filters_by_category(filled_store):
    results = filled_store.search("catch specific exceptions", category=Category.TESTING)

    assert [result.card for result in results] == [TESTING]


def test_search_respects_top_k(filled_store):
    assert len(filled_store.search("functions", top_k=2)) == 2


# --- delete ------------------------------------------------------------------


def test_delete_removes_only_that_card(filled_store):
    assert filled_store.delete("naming-001") is True
    assert filled_store.list_cards() == [ERRORS, TESTING]


def test_delete_unknown_id_returns_false(filled_store):
    assert filled_store.delete("naming-999") is False
    assert len(filled_store.list_cards()) == 3


# --- opening a store ---------------------------------------------------------


def test_vector_size_mismatch_is_rejected():
    client = QdrantClient(":memory:")
    HabitStore(client, FakeEmbedder(dim=8), "habits")

    with pytest.raises(ValueError, match="'habits' stores 8-dimensional vectors.*16"):
        HabitStore(client, FakeEmbedder(dim=16), "habits")


def test_embedded_mode_persists_between_runs(tmp_path, monkeypatch):
    monkeypatch.setattr(store_module, "Embedder", lambda model_name: FakeEmbedder())
    settings = Settings(_env_file=None, qdrant_url=None, qdrant_path=tmp_path / "db")
    first = HabitStore.from_settings(settings)
    first.upsert([NAMING])
    first.close()

    second = HabitStore.from_settings(settings)

    assert second.list_cards() == [NAMING]
    second.close()


def test_server_mode_connects_to_configured_url(monkeypatch):
    calls = []

    def fake_client(**kwargs):
        calls.append(kwargs)
        return QdrantClient(":memory:")

    monkeypatch.setattr(store_module, "QdrantClient", fake_client)

    HabitStore.from_settings(Settings(_env_file=None, qdrant_url="http://localhost:6333"))

    assert calls == [{"url": "http://localhost:6333"}]


# --- real embedding model ----------------------------------------------------


@pytest.mark.slow
def test_real_model_finds_card_by_meaning():
    embedder = Embedder("BAAI/bge-small-en-v1.5")
    store = HabitStore(QdrantClient(":memory:"), embedder, "habits")
    store.upsert([NAMING, ERRORS, TESTING])

    # Shares no key words with the card, so only a semantic match can find it.
    assert store.search("how should I deal with failures in a try block?")[0].card == ERRORS
