"""Store habit cards in Qdrant and search them by meaning."""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Self
from uuid import NAMESPACE_URL, uuid5

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    FieldCondition,
    Filter,
    MatchValue,
    PointStruct,
    VectorParams,
)

from codestyle_memory.config import Settings
from codestyle_memory.embedding import Embedder
from codestyle_memory.models import Category, HabitCard
from codestyle_memory.parser import parse_card

# Changing this namespace changes every point id, so stored cards would be duplicated.
_ID_NAMESPACE = uuid5(NAMESPACE_URL, "codestyle-memory/habit-card")
_PAGE_SIZE = 100


@dataclass(frozen=True)
class SearchResult:
    """A card found by a search, with its cosine similarity to the query."""

    card: HabitCard
    score: float


class HabitStore:
    """Habit cards kept in one Qdrant collection."""

    def __init__(self, client: QdrantClient, embedder: Embedder, collection: str) -> None:
        """Open the collection, creating it if it does not exist.

        Raises:
            ValueError: If the collection was created with a different vector size.
        """
        self._client = client
        self._embedder = embedder
        self._collection = collection
        self._ensure_collection()

    @classmethod
    def from_settings(cls, settings: Settings) -> Self:
        """Open the store on the configured server, or in the embedded folder without one."""
        embedder = Embedder(settings.embedding_model)
        if settings.uses_server:
            client = QdrantClient(url=settings.qdrant_url)
        else:
            client = QdrantClient(path=str(settings.qdrant_path))
        return cls(client, embedder, settings.collection_name)

    def upsert(self, cards: Sequence[HabitCard]) -> None:
        """Embed and save cards; a card whose id is already stored replaces the old one."""
        if not cards:
            return
        vectors = self._embedder.embed([card.raw_text for card in cards])
        points = [
            PointStruct(id=_point_id(card.id), vector=vector, payload=card.to_payload())
            for card, vector in zip(cards, vectors, strict=True)
        ]
        self._client.upsert(self._collection, points=points)

    def search(
        self, query: str, category: Category | None = None, top_k: int = 5
    ) -> list[SearchResult]:
        """Return up to ``top_k`` cards closest in meaning to ``query``, best first."""
        response = self._client.query_points(
            self._collection,
            query=self._embedder.embed_query(query),
            query_filter=_build_filter(category=category),
            limit=top_k,
        )
        return [
            SearchResult(card=parse_card(point.payload["text"]), score=point.score)
            for point in response.points
        ]

    def list_cards(
        self, category: Category | None = None, repo: str | None = None
    ) -> list[HabitCard]:
        """Return all stored cards sorted by id, optionally for one category and/or repo."""
        cards: list[HabitCard] = []
        offset = None
        while True:
            records, offset = self._client.scroll(
                self._collection,
                scroll_filter=_build_filter(category=category, source_repo=repo),
                limit=_PAGE_SIZE,
                offset=offset,
            )
            cards.extend(parse_card(record.payload["text"]) for record in records)
            if offset is None:
                return sorted(cards, key=lambda card: card.id)

    def delete(self, card_id: str) -> bool:
        """Delete one card. Return False when no card has this id."""
        point_id = _point_id(card_id)
        if not self._client.retrieve(self._collection, ids=[point_id], with_payload=False):
            return False
        self._client.delete(self._collection, points_selector=[point_id])
        return True

    def close(self) -> None:
        """Close the client; in embedded mode this releases the lock on the storage folder."""
        self._client.close()

    def _ensure_collection(self) -> None:
        """Create the collection, or check that an existing one fits the embedding model."""
        dim = self._embedder.dim
        if not self._client.collection_exists(self._collection):
            self._client.create_collection(
                self._collection,
                vectors_config=VectorParams(size=dim, distance=Distance.COSINE),
            )
            return
        stored_dim = self._client.get_collection(self._collection).config.params.vectors.size
        if stored_dim != dim:
            raise ValueError(
                f"collection '{self._collection}' stores {stored_dim}-dimensional vectors, but the "
                f"embedding model produces {dim}; use another CODESTYLE_COLLECTION_NAME or "
                "delete the collection and ingest the cards again"
            )


def _point_id(card_id: str) -> str:
    """Return the fixed Qdrant id of a card (Qdrant accepts only integers and UUIDs)."""
    return str(uuid5(_ID_NAMESPACE, card_id))


def _build_filter(**fields: str | None) -> Filter | None:
    """Return a filter matching every given payload field; None values are ignored."""
    conditions = [
        FieldCondition(key=key, match=MatchValue(value=value))
        for key, value in fields.items()
        if value is not None
    ]
    return Filter(must=conditions) if conditions else None
