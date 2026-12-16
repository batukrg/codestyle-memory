from pathlib import Path

from codestyle_memory.config import Settings


def test_defaults_use_embedded_mode():
    settings = Settings(_env_file=None)

    assert settings.qdrant_url is None
    assert settings.uses_server is False
    assert settings.qdrant_path == Path(".qdrant_data")
    assert settings.collection_name == "habits"
    assert settings.embedding_model == "BAAI/bge-small-en-v1.5"
    assert settings.habits_dir == Path("habits")


def test_env_vars_override_defaults(monkeypatch):
    monkeypatch.setenv("CODESTYLE_QDRANT_URL", "http://localhost:6333")
    monkeypatch.setenv("CODESTYLE_EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

    settings = Settings(_env_file=None)

    assert settings.uses_server is True
    assert settings.qdrant_url == "http://localhost:6333"
    assert settings.embedding_model == "sentence-transformers/all-MiniLM-L6-v2"


def test_empty_url_means_embedded_mode(monkeypatch):
    monkeypatch.setenv("CODESTYLE_QDRANT_URL", "")

    assert Settings(_env_file=None).uses_server is False


def test_env_file_is_read(tmp_path):
    env_file = tmp_path / ".env"
    env_file.write_text("CODESTYLE_COLLECTION_NAME=my_habits\n", encoding="utf-8")

    assert Settings(_env_file=env_file).collection_name == "my_habits"
