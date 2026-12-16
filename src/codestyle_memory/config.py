"""Application settings loaded from environment variables and an optional `.env` file."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration.

    Every field can be overridden with an environment variable prefixed with
    ``CODESTYLE_`` (for example ``CODESTYLE_QDRANT_URL``) or in a `.env` file.
    """

    model_config = SettingsConfigDict(
        env_prefix="CODESTYLE_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    qdrant_url: str | None = None
    """Qdrant server URL. When empty, embedded local mode at ``qdrant_path`` is used."""

    qdrant_path: Path = Path(".qdrant_data")
    """Storage folder for embedded local mode."""

    collection_name: str = "habits"
    """Qdrant collection holding habit cards."""

    embedding_model: str = "BAAI/bge-small-en-v1.5"
    """fastembed model name used to embed habit cards."""

    habits_dir: Path = Path("habits")
    """Default folder containing habit card markdown files."""

    @property
    def uses_server(self) -> bool:
        """Return True when a Qdrant server URL is configured."""
        return bool(self.qdrant_url)


@lru_cache
def get_settings() -> Settings:
    """Return the cached application settings."""
    return Settings()
