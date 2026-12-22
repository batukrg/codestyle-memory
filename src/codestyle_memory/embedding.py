"""Turn text into vectors with a local fastembed model."""

from collections.abc import Sequence
from functools import lru_cache

from fastembed import TextEmbedding


class Embedder:
    """Embeds cards and search queries with one fastembed model.

    The model is loaded (and downloaded the first time) only when something is embedded,
    so listing or deleting cards stays fast. Embedders of the same model share it.
    """

    def __init__(self, model_name: str) -> None:
        """Select the model without loading it.

        Raises:
            ValueError: If fastembed does not support ``model_name``.
        """
        self._model_name = model_name
        self.dim: int = TextEmbedding.get_embedding_size(model_name)

    def embed(self, texts: Sequence[str]) -> list[list[float]]:
        """Return one vector per stored text, in the same order."""
        return [vector.tolist() for vector in _load_model(self._model_name).embed(texts)]

    def embed_query(self, query: str) -> list[float]:
        """Return the vector of a search query (some models encode queries differently)."""
        return next(iter(_load_model(self._model_name).query_embed(query))).tolist()


@lru_cache(maxsize=1)
def _load_model(model_name: str) -> TextEmbedding:
    """Load a model once per process; the MCP server creates an `Embedder` for every call."""
    return TextEmbedding(model_name)
