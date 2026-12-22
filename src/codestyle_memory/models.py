"""Data models for habit cards."""

from enum import StrEnum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class Category(StrEnum):
    """Area of coding style a habit card describes."""

    NAMING = "naming"
    STRUCTURE = "structure"
    ERROR_HANDLING = "error_handling"
    COMMENTS_DOCS = "comments_docs"
    TESTING = "testing"
    DEPENDENCIES = "dependencies"
    FORMATTING = "formatting"
    PATTERNS = "patterns"


class HabitCard(BaseModel):
    """One coding habit of a developer, read from a markdown card.

    Frontmatter fields are validated here; ``rule``, ``example`` and
    ``counter_example`` come from the card's sections. ``raw_text`` is the
    whole card as written, which is what gets embedded. A card is identified by
    ``source_repo`` and ``id`` together, so two repos can both have a ``naming-001``.
    """

    model_config = ConfigDict(frozen=True)

    id: str = Field(pattern=r"^[a-z_]+-\d{3}$")
    category: Category
    title: str = Field(min_length=1)
    confidence: float = Field(ge=0.0, le=1.0)
    evidence_count: int = Field(ge=0)
    source_repo: str = Field(min_length=1)
    rule: str = Field(min_length=1)
    example: str = ""
    counter_example: str = ""
    raw_text: str

    def to_payload(self) -> dict[str, Any]:
        """Return the JSON-friendly payload stored next to the card's vector in Qdrant."""
        return {
            "id": self.id,
            "category": self.category.value,
            "title": self.title,
            "confidence": self.confidence,
            "evidence_count": self.evidence_count,
            "source_repo": self.source_repo,
            "text": self.raw_text,
        }
