# İlerleme

**Şu an: Aşama 3 tamamlandı — sıradaki iş: Aşama 4 (`profile.py`, `server.py`,
`tests/test_server.py`, README'ye `claude mcp add ...`).**

---

## Aşama 3 — Statik metrikler (2026-12-22)

**Yapılanlar**
- `metrics/__init__.py`: `analyze_repo(repo_path)` ve uzantıya göre analizör kaydı.
- `metrics/base.py`: `RepoMetrics` ve alt modelleri, `LanguageAnalyzer` protokolü,
  `find_source_files` (bağımlılık, derleme çıktısı, gizli klasör ve sanal ortamları atlar).
- `metrics/python_metrics.py`: `PythonAnalyzer` (`ast`): isimlendirme, fonksiyon uzunluğu, type hint,
  docstring, import ve hata yönetimi metrikleri. Söz dizimi hatalı dosyalar listelenir, analizi durdurmaz.
- Örnek repo `tests/fixtures/sample_repo/`: bilerek düzensiz, bu yüzden ruff dışında bırakıldı.

**Dosyalar**
`src/codestyle_memory/metrics/*.py`, `tests/test_python_metrics.py`, `tests/fixtures/sample_repo/`,
`tests/conftest.py`,
`pyproject.toml`

**Test durumu**
`uv run pytest` 93/93 geçti (38 yeni); `ruff check` ve `ruff format --check` temiz. Analizör projenin
kendi `src/` klasöründe çalıştırıldı.
`tests/conftest.py` testlerden önce `CODESTYLE_` değişkenlerini temizler; testler terminaldeki ayarlardan
etkilenmez (değişkenler ayarlıyken ve ayarlı değilken 93/93).

**Plandan sapmalar**
- İsim stillerine `single_word` ve `UPPER_CASE` eklendi (karar 19).
- Kayıt `base.py` yerine `metrics/__init__.py`'de; analizör dosya listesini hazır alır (karar 21).

**Bilinen sınırlar**
- İç içe ve özel fonksiyonlar docstring oranına dahildir.
- Bir kütüphanenin kendi koduyla aynı adı taşıyan üst seviye klasör veya dosya varsa o kütüphane
  "kendi modülü" sayılır ve listede görünmez.

**Commit önerisi**
- EN: `feat: add ast-based Python style metrics analyzer with tests`
- TR: "feat: ast tabanlı Python stil metrikleri analizörünü testleriyle ekle"

---

## Aşama 2 — Embedding ve Qdrant store (2026-12-22)

**Yapılanlar**
- `embedding.py`: `Embedder` (model ilk kullanımda yüklenir; `embed`, `embed_query`, `dim`;
  desteklenmeyen model adı hemen `ValueError`).
- `store.py`: `HabitStore` (`upsert`, `search`, `list_cards`, `delete`, `close`, `from_settings`)
  ve `SearchResult` (kart + skor). Koleksiyon açılışta oluşturulur, vektör boyutu kontrol edilir.
- README: Docker sunucu modunu ve dashboard'u deneme adımları.
- `docker-compose.yml`: portlar sadece `127.0.0.1`'e açık (karar 17), imaj `v1.21.0`'a sabit (karar 18).

**Dosyalar**
`src/codestyle_memory/embedding.py`, `src/codestyle_memory/store.py`, `tests/test_embedding.py`,
`tests/test_store.py`, `README.md`, `docker-compose.yml`

**Test durumu**
`uv run pytest` 55/55 geçti (20 yeni, 2'si gerçek modelle `slow`); `ruff check` ve
`ruff format --check` temiz. README'deki deneme betiği gömülü modda çalıştırıldı. Sunucu modu
gerçek Qdrant ile denendi ve çalıştı (kullanıcı, 2026-12-22; sunucu 1.21.0, qdrant-client 1.20.1);
ekleme, listeleme, arama ve silme ayrıca geçici bir koleksiyonda doğrulandı.

**Plandan sapmalar**
- `list` + `get_all` yerine tek `list_cards(category, repo)`; `ensure_collection` dışarıya açık değil,
  store açılırken çalışır (kararlar 14-16).

**Bilinen sınırlar**
- Gömülü mod klasörü kilitler: aynı anda tek süreç açabilir. Aşama 4'te birden çok Claude Code
  oturumu açılırsa sunucu modu gerekir.

**Commit önerisi**
- EN: `feat: add fastembed embedder and Qdrant habit store with tests`
- TR: "feat: fastembed embedder'ını ve Qdrant alışkanlık deposunu testleriyle ekle"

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
