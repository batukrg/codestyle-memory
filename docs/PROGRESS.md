# İlerleme

**Şu an: Aşama 0 tamamlandı — sıradaki iş: Aşama 1 (`models.py` HabitCard modeli, `parser.py`,
`tests/test_parser.py` + fixture kartları).**

---

## Aşama 0 — Proje iskeleti (2026-12-16)

**Yapılanlar**
- `git init`, `.gitignore` (.venv, .env, .qdrant_data, cache klasörleri). Commit kullanıcıda.
- `pyproject.toml`: uv + hatchling, bağımlılıklar (fastembed, mcp, pydantic, pydantic-settings,
  pyyaml, qdrant-client), dev grubu (pytest, ruff), ruff kuralları (E, W, F, I, UP, B, SIM, ANN, D;
  testlerde ANN/D muaf), pytest `slow` marker.
- `config.py`: `Settings` (env öneki `CODESTYLE_`, `.env` okur), `uses_server`, `get_settings()`.
- `docker-compose.yml` (opsiyonel Qdrant sunucusu), `.env.example`, README taslağı.
- Kalıcı proje bilgisi: `CLAUDE.md`, `docs/ARCHITECTURE.md`, `docs/PROGRESS.md`, `docs/DECISIONS.md`.

**Dosyalar**
`.gitignore`, `.python-version`, `.env.example`, `docker-compose.yml`, `pyproject.toml`, `uv.lock`,
`README.md`, `CLAUDE.md`, `docs/*.md`, `habits/.gitkeep`, `src/codestyle_memory/__init__.py`,
`src/codestyle_memory/config.py`, `tests/test_config.py`

**Test durumu**
`uv run pytest` 4/4 geçti; `ruff check` ve `ruff format --check` temiz. Python 3.12.13.
Kurulu sürümler: mcp 2.3.0, fastembed 0.10.0, qdrant-client 1.20.1, pydantic 2.14.4.

**Plandan sapmalar**
- Env değişkenleri `CODESTYLE_` önekli (`CODESTYLE_QDRANT_URL`), planda öneksizdi.
- mcp 2.x kuruldu; FastMCP adı `MCPServer` oldu. `mcp>=2.0,<3` sabitlendi.
- `server.py` vb. boş modüller oluşturulmadı; her modül kendi aşamasında eklenecek. Console script
  (`codestyle-memory`) Aşama 4'te `pyproject.toml`'a eklenecek.

**Commit önerisi**
- EN: `chore: scaffold project with uv, ruff, pytest, Qdrant config and docker-compose`
- TR: "chore: proje iskeletini uv, ruff, pytest, Qdrant ayarları ve docker-compose ile kur"
