# İlerleme

**Şu an: planlanan bütün aşamalar (0-6) bitti; başka bilgisayara kurulum hazırlandı; skill'lere GitHub
linkiyle çalışma eklendi.** Linkle gerçek bir kart çıkarma henüz denenmedi.
Sıradaki: yeniden yazılan geçmişi GitHub'a göndermek, sonra repoyu public yapmak (şu an private; hoca ancak o zaman klonlayabilir). Olası devam işleri: [Gelecekte yapılabilecekler](#gelecekte-yapılabilecekler).

**Çalışan kurulum:** MCP sunucusu Docker'daki Qdrant'ı (`codestyle-qdrant`, `127.0.0.1:6333`) ve bu repodaki
`habits/` klasörünü kullanıyor. Veritabanında 218 kart var: project-a 51, project-b 50, project-c 54,
tinydb 63.

## Gelecekte yapılabilecekler

- GitHub linkiyle uçtan uca bir deneme yapmak; linklerin aramaya etkisini ölçmek.
- Kartın kapsamını (yalnız paket, yalnız testler) zorunlu yazdırmak; TinyDB'de iki ölçünün farkı buradan
  geliyor.
- Yazılmamış karşı örnekleri azaltmak: v2'nin denendiği dört projede de görülen bir kart hatası.
- Deneyleri tekrarlamak, bağımsız bir insana puanlatmak ve skill'siz düz istemle karşılaştırmak.
- Kod yazma deneyini gerçek bir projenin kartlarıyla yapmak ve yazılan kodu çalıştırmak.
- `analyze_metrics`'e Python dışında bir dil eklemek.

---

## GitHub linkiyle çalışma (tamamlandı, 2026-12-22)

**Yapılanlar**
- `extract-coding-habits`: isteğe bağlı GitHub linki. Klonla, kartları çıkar, yükle, klonu sil; kart varsa sor;
  sonunda `source_repo` adını ve kullanılacak komutu göster. Linksiz akış, kart kuralları ve confidence
  tablosu değişmedi.
- `scripts/github_repo.py` (skill klasöründe): `info`, `clone`, `remove` (karar 39, 40).
- `write-in-my-style`: link verilirse kartları kullanır, yoksa önce çıkarma akışını çalıştırır.
- Linkten çıkan kartlar `habits/_github/<sahip-proje>/` altında; git'e girmez, `ingest_habits` okur (karar 41).
- `server.py`: yalnız `get_habits_dir` açıklaması güncellendi.
- **Deney sonuçları (Deney 1-5) bu özellikten önceki sürüme aittir**; README ve EVALUATION.md'ye yazıldı.

**Dosyalar**
`.claude/skills/extract-coding-habits/{SKILL.md,scripts/github_repo.py}`, `.claude/skills/write-in-my-style/SKILL.md`,
`tests/{test_github_repo,test_skills}.py`, `.gitignore`, `pyproject.toml`, `src/codestyle_memory/server.py`,
`README.md`, `docs/*.md`

**Test durumu**
`pytest` 217/217 geçti (`slow` dahil, 38 yeni); `ruff check` ve `ruff format --check` temiz. Testler gerçek git ile
yerel bir repodan klonlar. Betik ayrıca başka bir klasörden, skill bağlantısı üzerinden `octocat/Hello-World` ile
denendi: klonlama, satır linki (HTTP 200) ve silme çalıştı; var olmayan repoda geçici klasör kalmadı. Açık MCP
sunucusu `.venv` içindeki exe'yi kilitlediği için testler geçici bir ortamda çalıştırıldı.
Skill'lerin yeni adımları bir asistanla **denenmedi**; kart çıkarma çalıştırılmadı.

**Bilinen sınırlar**
- Yalnız varsayılan dalın son commit'i incelenir. Çok uzun dosya yolu içeren repolar Windows'ta klonlanamayabilir.
- Oturum çıkarma sırasında kapanırsa klon geçici klasörde kalır (`codestyle-clone-*`).
- `analyze_metrics` yalnız Python ölçer; başka dildeki repolarda kartlar okuma ve aramaya dayanır.

**Commit önerisi**
- EN: `feat: extract habits from GitHub links with a tested clone and cleanup script`
- TR: "feat: test edilmiş klonlama ve temizleme betiğiyle GitHub linklerinden alışkanlık çıkar"

---

## Kurulum hazırlığı (tamamlandı, 2026-12-22)

**Yapılanlar**
- README'nin başına Türkçe "Kurulum" bölümü: yapıştırılacak istek ve Claude Code'un izleyeceği yedi adım
  (karar 38). `claude mcp add` komutunda `"--"` tırnaklandı, model boyutu ölçülen değere (65 MB) düzeltildi.
- `docs/KURULUM.md`: elle kurulum, testler, iki stille deneme, kart çıkarma, kaldırma.
- `scripts/demo_search.py` ve `tests/test_demo_search.py` (7 test); `pyproject.toml`: `scripts` klasörü
  pytest yoluna ve ruff `src` listesine eklendi.
- Public öncesi tarama (13 commit, desen aramasıyla): şifre, anahtar, `.env` ve `C:\Users\...` yolu yok.
  Bazı belgelerde `C:\SchoolProjects\...` yolları geçiyor.
- Commit'lerdeki kişisel e-posta, `git-filter-repo` ile GitHub'ın `noreply` adresine çevrildi. 14 commit'in
  hash'i değişti; dosyalar, tarihler ve mesajlar aynı. `EVALUATION.md`'deki iki hash güncellendi. Yeniden
  yazma öncesinin yedeği repo dışında (`codestyle-memory-yedek.bundle`); eski e-postayı içerir, paylaşılmaz.

**Test durumu**
GitHub'dan alınan temiz klonda (yeni dosyalar kopyalanarak, boş model önbelleğiyle, `.env` olmadan):
`uv sync`, 179/179 test, `demo_search` (218 kart yüklendi) ve belgedeki komutla başlatılan MCP sunucusu
(7 araç, 218 kart) çalıştı. `claude mcp add` ve skill bağlama **çalıştırılmadı**; komutların söz dizimi ve
bağlantı davranışı (deneme klasörlerinde) kontrol edildi. winget kurulumları ve iki stille yazdırma da
denenmedi.

---

## Aşama 6 — Uçtan uca demo (tamamlandı, 2026-12-22)

**Yapılanlar: TinyDB ve kapanış (2026-12-22)**
- TinyDB'den 63 kart çıkarıldı (`habits/tinydb/`). Doğru kart: 54/63 (%85,7), katı ölçüyle 45/63 (%71,4).
  Cevap anahtarı olmadığı için bu bulma oranı değil, kart doğruluğudur (karar 37).
- Geliştirici rastgele 3 kartı komutlarla kontrol etti, üçü de tuttu; küçük bir göz kontrolü, ikisi kısmi.
- `evaluation/results/results-tinydb.md`; `docs/EVALUATION.md` içinde Deney 5.
- `THIRD_PARTY_NOTICES.md`: TinyDB'nin adresi, incelenen commit ve MIT bildirimi. Kaynak kod kopyalanmadı.
- README: TinyDB sonucu, diyagramda `habits/<repo>/*.md` düzeltmesi, 5 dakikalık demo senaryosu.
- MCP sunucusu artık Docker'daki Qdrant'ı ve bu repodaki `habits/` klasörünü kullanıyor.

**Dosyalar (kapanış)**
`habits/tinydb/`, `evaluation/{README.md,results/results-tinydb.md}`, `THIRD_PARTY_NOTICES.md`, `README.md`,
`docs/{EVALUATION,PROGRESS,DECISIONS,ARCHITECTURE}.md`

**Test durumu (kapanış)**
Kod değişmedi. `pytest` 172/172 geçti (`slow` dahil); `ruff check` ve `ruff format --check` temiz.
`habits/` altındaki 218 kart parser ile hatasız okundu; MCP sunucusunun `habits/` klasörünü kullandığı ve
Docker'daki Qdrant'ta 218 kart olduğu ayrıca kontrol edildi. Demo senaryosu baştan sona denenmedi, süreler
tahminidir. Diyagram düzeltmesinin görünümü tarayıcıda kontrol edilmedi.

**Yapılanlar: deneylerin belgelenmesi (2026-12-22)**
- Sonuçlar (her deneme bir kez, Opus 5.6 medium):

  | Çıkarma, v2 | project-a | project-b | project-c |
  |---|---|---|---|
  | Bulma puanı (/10) | 10 | 10 | 10 |
  | Yanlış kart | 6/51 (%11,8) | 5/50 (%10,0) | 10/54 (%18,5) |

  | Yazma | A uyumu | B uyumu |
  |---|---|---|
  | Skill'siz | 6/10 | 0/10 |
  | A kartlarıyla | 10/10 | 0/10 |
  | B kartlarıyla | 0/10 | 9/10 |

  project-c'deki iki tuzağa da düşülmedi.
- `evaluation/`: cevap anahtarları, dört sonuç dosyası, üç örnek proje, yazılan üç çıktı, v1 kartları ve
  eski yolları açıklayan `README.md` (karar 36). Kaynak klasörler silinmedi.
- `habits/`: v1 kartları `evaluation/v1-cards/`'a taşındı, yerine v2 kartları (a, b, c; 155 kart) geldi.
- `pyproject.toml`: `evaluation/` ruff ve pytest dışında.
- `docs/EVALUATION.md`: v2, project-c, tuzaklar, yazma deneyi ve genel sınırlılıklar.
- README: mermaid mimari diyagramı ve sonuç tablosu.

**Dosyalar (belgeleme)**
`evaluation/`, `habits/project-{a,b,c}/`, `pyproject.toml`, `README.md`,
`docs/{EVALUATION,PROGRESS,DECISIONS,ARCHITECTURE}.md`

**Test durumu (belgeleme)**
`uv run pytest` 172/172 geçti (`slow` dahil); `ruff check` ve `ruff format --check` temiz. `pytest .` de
`evaluation/` içinden test toplamıyor. 155 v2 ve 50 v1 kartı parser ile hatasız okundu; kopyalar kaynakla
aynı. Açık MCP sunucusu `.venv` içindeki exe dosyasını kilitlediği için kontroller geçici bir ortamda yapıldı.
Yazma deneyinin çıktıları çalıştırılmadı.

**Yapılanlar: v2 hazırlığı (2026-12-22)**
- `extract-coding-habits`: temel tercihler ve standart kütüphane seçimleri (karar 31), confidence tablosu
  (karar 33), yüklemeden önce karşı örnek araması (karar 34), uydurma örnek kart ve başka repoların
  kartlarını okumama (karar 35).
- `analyze_metrics`: yeni `strings` bölümü; tırnak tipi `tokenize`, f-string / `%` / `.format` oranları
  `ast` ile (karar 32).
- `docs/EVALUATION.md`: v1 bulgusu ve v2 değişikliği tablosu. v1 sonuçları ve kartları değişmedi.

**Dosyalar (v2)**
`.claude/skills/extract-coding-habits/SKILL.md`, `src/codestyle_memory/metrics/{base,python_metrics}.py`,
`src/codestyle_memory/server.py`, `tests/test_python_metrics.py`, `tests/test_skills.py`, `docs/*.md`

**Test durumu (v2)**
`uv run pytest` 172/172 geçti (`slow` dahil); `ruff check` ve `ruff format --check` temiz. Metrik testleri
Python 3.11 ve 3.14'te de geçti (3.11'de yalnız 3.12 söz dizimi isteyen 1 test atlandı).
Skill'in bir asistanı doğru yönlendirdiği denenmedi; yalnız kart biçimi ve tablo test edildi.

**Yapılanlar: v1 çıkarma deneyi (2026-12-22)**
- İki sentetik projeden 25'er kart çıkarıldı ve repo dışındaki cevap anahtarıyla puanlandı:

  | | project-a | project-b |
  |---|---|---|
  | Bulma puanı (/10) | 8,5 | 9,5 |
  | Yanlış kart | 7/25 (%28) | 3/25 (%12) |

- `docs/EVALUATION.md`: kurulum, puanlama, sonuçlar, kısmen bulunan kurallar, yanlış kartlar, sınırlılıklar.
- v1 kartları kanıttır, değiştirilmez (şimdi `evaluation/v1-cards/` altında).
- `pyproject.toml`: `habits/` ruff dışında bırakıldı. `ruff format` markdown içindeki kodu da biçimlendiriyor;
  13 kartın alıntılarını (ör. tek tırnakları) değiştirecekti.

**Dosyalar (v1)**
`docs/EVALUATION.md`, `docs/PROGRESS.md`, `pyproject.toml`, v1 kartları. Projeler ve cevap anahtarı o
sırada repo dışındaydı.

**Test durumu (v1)**
Bu adımda kod değişmedi. `uv run pytest -m "not slow"` 142/142 geçti (2 `slow` test çalıştırılmadı);
`ruff check` ve `ruff format --check` temiz. 50 kartın hepsi parser ile hatasız okundu.

**Bilinen sınırlar**
- Cevap anahtarları repoda olduğu için A, B ve C ile yapılacak yeni çıkarma temiz olmaz; yeni ölçüm yeni
  proje ister.
- MCP sunucusu Docker'a bağlı: `codestyle-qdrant` çalışmıyorsa kart araçları hata verir. Gömülü modun
  `.qdrant_data/` klasörü ayrı bir veritabanıdır ve güncel olmayabilir.
- `strings` yalnız metin sabitlerini görür; değişkende tutulan biçim metinleri sayılmaz.
- Confidence tablosunun eşikleri deneyle bulunmadı.

**Commit önerisi**
- EN: `docs: add TinyDB evaluation and demo scenario, complete stage 6`
- TR: "docs: TinyDB değerlendirmesini ve demo senaryosunu ekle, aşama 6'yı tamamla"

---

## Aşama 5 — Metriklerin ayrılması ve iki skill (2026-12-22)

**Yapılanlar**
- `metrics/`: kaynak ve test kodu ayrı sonuç olarak döner (`scope`); isteğe bağlı `exclude` (karar 27).
- `server.py`: `analyze_metrics`'e `exclude`; yeni salt okunur `get_habits_dir` aracı (karar 28).
- `.claude/skills/extract-coding-habits/SKILL.md`: kart çıkarma adımları, kart şablonu, kanıt kontrolü.
- `.claude/skills/write-in-my-style/SKILL.md`: repo seçimi, filtreli arama, çelişki sırası, kart listesi.
- `tests/test_skills.py`: kart şablonunu parser ile okur; skill'lerde geçen araç adlarını ve kategorileri
  kodla karşılaştırır.
- README: kartların yeri, skill'leri tüm projelere kurma adımları.

**Dosyalar**
`src/codestyle_memory/metrics/*.py`, `src/codestyle_memory/server.py`, `.claude/skills/*/SKILL.md`,
`tests/test_python_metrics.py`, `tests/test_server.py`, `tests/test_skills.py`, `README.md`, `docs/*.md`

**Test durumu**
`uv run pytest` 144/144 geçti; `ruff check` ve `ruff format --check` temiz. Bu repoda parametrelerin
type hint oranı: `source` %100 (78/78), `tests` %8,5 (10/118).
Skill'lerin bir asistanı doğru yönlendirip yönlendirmediği henüz denenmedi; yalnızca biçimleri test edildi.
README'deki kurulum adımları da çalıştırılmadı.

**Plandan sapmalar**
- `habits/example/` oluşturulmadı; örnek kart skill dosyasında (karar 30).
- Plandaki altı araca yedinci olarak `get_habits_dir` eklendi.

**Bilinen sınırlar**
- Hiçbir dosyayla eşleşmeyen `exclude` kalıbı hata vermez; skill `file_count` ile kontrol eder.
- Açık olan MCP sunucuları yeni aracı görmez; Claude Code oturumu yeniden başlatılmalı.

**Commit önerisi**
- EN: `feat: split source and test metrics and add habit extraction and style-writing skills`
- TR: "feat: kaynak ve test metriklerini ayır, alışkanlık çıkarma ve stile uygun yazma skill'lerini ekle"

---

## Aşama 4 — Stil profili ve MCP sunucusu (2026-12-22)

**Yapılanlar**
- `profile.py`: `build_style_profile(cards)`; kategori başına en güçlü 3 kural (confidence × evidence).
- `server.py`: 6 araçlı stdio MCP sunucusu, İngilizce araç ve parametre açıklamaları, sunucu geneli
  `instructions`, salt okunur / yıkıcı araç işaretleri. Konsol komutu: `codestyle-memory`.
- `store.py`: `StoreUnavailableError`; klasör kilitliyse veya Qdrant sunucusuna ulaşılamıyorsa ne
  yapılacağını söyler. Açılış başarısız olursa istemci kapatılır, klasör kilitli kalmaz.
- `embedding.py`: model süreç başına bir kez yüklenir.
- README: MCP araçları ve Claude Code'a ekleme adımları.
- Kart kimliği `source_repo` + `id` oldu (karar 25): farklı repoların aynı id'li kartları yan yana durur;
  arama ve listelemede `repo` filtresi, silmede zorunlu `repo` parametresi var.
- Aşama 6 demo planı kararlaştırıldı (karar 26).

**Dosyalar**
`src/codestyle_memory/{profile,server,store,embedding}.py`, `tests/test_profile.py`,
`tests/test_server.py`, `tests/test_store.py`, `tests/test_parser.py`, `tests/helpers.py`,
`src/codestyle_memory/{models,parser}.py`, `pyproject.toml`, `README.md`,
`.env.example`, `docker-compose.yml`

**Test durumu**
`uv run pytest` 115/115 geçti (22 yeni); `ruff check` ve `ruff format --check` temiz.
`test_server_works_over_stdio` sunucuyu ayrı süreçte başlatır, 6 aracı listeler, ikisini çağırır.
Ayrıca gerçek modelle, aynı anda açık iki sunucuyla gömülü modda ve Docker'daki Qdrant ile denendi;
kilitli klasör mesajı başka bir süreç klasörü tutarken doğrulandı. Claude Code içinden henüz denenmedi.

**Plandan sapmalar**
- Store her çağrıda açılıp kapanır (karar 22); klasör yolları mutlak olmalı (karar 23).
- `ingest_habits`'te `directory` opsiyonel; `delete_habit` parametreleri `card_id` ve `repo`.
- Belgelerde `localhost` yerine `127.0.0.1` (karar 24).

**Bilinen sınırlar**
- Karar 25'ten önce kaydedilmiş kartlar yeniden yüklenirse kopya oluşur; koleksiyon bir kez silinip
  kartlar yeniden yüklenmeli.

**Commit önerisi**
- EN: `feat: add style profile and stdio MCP server with six habit tools`
- TR: "feat: stil profilini ve altı alışkanlık aracı sunan stdio MCP sunucusunu ekle"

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
