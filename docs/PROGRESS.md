# İlerleme

**Şu an: Aşama 1 tamamlandı — sıradaki iş: Aşama 2 (`embedding.py`, `store.py`,
`tests/test_store.py`: `QdrantClient(":memory:")`, sahte deterministik embedder, bir `slow` test).**

---

## Aşama 1 — HabitCard modeli ve parser (2026-12-16)

**Yapılanlar**
- `models.py`: `Category` (8 değerli StrEnum), `HabitCard` (frozen Pydantic modeli; id deseni
  `^[a-z_]+-\d{3}$`, confidence 0..1, evidence_count >= 0, boş olmayan title/source_repo/rule),
  `to_payload()` (id, category, title, confidence, evidence_count, source_repo, text).
- `parser.py`: `parse_card(text)` (BOM ve CRLF temizliği, `---` frontmatter + `yaml.safe_load`,
  `##` başlıklarına göre bölümler, kod bloğu içindeki `##` satırları başlık sayılmaz, İngilizce/Türkçe
  başlıklar büyük-küçük harf duyarsız, Pydantic hataları tek satırlık okunur mesaja çevrilir);
  `load_cards(directory)` (alt klasörler dahil `*.md`, geçerli kartlar + `(path, hata)` listesi,
  tekrarlanan id hata olarak raporlanır, klasör yoksa `NotADirectoryError`). Hata sınıfı:
  `CardParseError(ValueError)`.
- Fixture kartları: `tests/fixtures/cards/` (geçerli, Türkçe başlıklı, eksik alan, hatalı kategori,
  aralık dışı confidence).

**Dosyalar**
`src/codestyle_memory/models.py`, `src/codestyle_memory/parser.py`, `tests/test_parser.py`,
`tests/fixtures/cards/*.md`

**Test durumu**
`uv run pytest` 35/35 geçti (31 yeni); `ruff check` ve `ruff format --check` temiz.

**Plandan sapmalar**
- `example` ve `counter_example` opsiyonel (varsayılan boş); sadece `rule` zorunlu.
- Payload'a `title` ve `evidence_count` da eklendi (liste ve profil için gerekli).
- `load_cards` tekrarlanan id'leri reddediyor (sessiz üzerine yazmayı önlemek için).
- "evidence < 3 ise confidence <= 0.4" kuralı modelde zorlanmadı; skill talimatı olarak kalacak.

**Commit önerisi**
- EN: `feat: add HabitCard model and markdown card parser with tests`
- TR: "feat: HabitCard modelini ve markdown kart parser'ını testleriyle ekle"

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
