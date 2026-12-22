import pytest

from codestyle_memory import embedding
from codestyle_memory.embedding import Embedder

MODEL = "BAAI/bge-small-en-v1.5"


def test_dim_is_known_without_loading_the_model(monkeypatch):
    def fail_on_load(*args, **kwargs):
        raise AssertionError("model must not be loaded")

    monkeypatch.setattr(embedding.TextEmbedding, "__init__", fail_on_load)

    assert Embedder(MODEL).dim == 384


def test_unknown_model_is_rejected_on_creation():
    with pytest.raises(ValueError, match="no-such-model"):
        Embedder("no-such-model")


@pytest.mark.slow
def test_real_model_vectors_have_declared_size():
    embedder = Embedder(MODEL)

    vectors = embedder.embed(["first text", "second text"])

    assert [len(vector) for vector in vectors] == [embedder.dim, embedder.dim]
    assert len(embedder.embed_query("a question")) == embedder.dim
