# Kararlar

Projede verilen önemli kararlar. Her kayıt: **Karar / Neden / Alternatifler**.

---

## 1. Lokal LLM yerine Claude Code skill + MCP

**Karar:** Alışkanlık analizini ayrı bir lokal dil modeli değil, Claude Code'un kendisi bir skill
(talimat dosyası) aracılığıyla yapar. Sonuçlar MCP sunucusu üzerinden geri sorgulanır.

**Neden:** Kodu zaten yazan asistan, analizi de en iyi yapabilecek araçtır. Lokal LLM kurmak
güçlü donanım, model indirme ve ayar gerektirir; analiz kalitesi de daha düşük olur. MCP, Claude Code
ve Codex gibi farklı asistanların aynı alışkanlık hafızasını kullanabilmesini sağlayan açık bir
standarttır.

**Alternatifler:** Ollama ile lokal model (ağır, düşük kalite); sadece statik metrikler (stilin
"neden"ini ve örnekleri yakalayamaz); bulut API'sine doğrudan istek atan ayrı bir servis (API anahtarı
ve maliyet gerektirir).

## 2. Qdrant çift mod: gömülü (varsayılan) + Docker

**Karar:** `CODESTYLE_QDRANT_URL` boşsa Qdrant, `qdrant-client`'ın gömülü modunda `.qdrant_data/`
klasörüne yazar. URL verilirse Docker'daki Qdrant sunucusuna bağlanır. Testler bellek içi (`:memory:`)
modu kullanır.

**Neden:** Proje kurulumsuz çalışabilmeli (karar verildiğinde geliştirme makinesinde Docker yoktu;
2026-12-22'de kuruldu, varsayılan yine gömülü mod). Aynı kod, tek bir ayarla
gerçek sunucuya da geçebiliyor; bu, ileride büyütme yolunu açık tutuyor.

**Alternatifler:** Sadece Docker (kurulum yükü, demo riski); Chroma/FAISS gibi başka vektör
veritabanları (Qdrant'ın filtreleme ve payload desteği bu iş için uygun, gömülü + sunucu modunu aynı
API ile sunuyor).

## 3. Embedding: fastembed + BAAI/bge-small-en-v1.5

**Karar:** Habit kartları `fastembed` kütüphanesiyle, `BAAI/bge-small-en-v1.5` modeliyle vektöre
çevrilir. Model adı config'den değiştirilebilir.

**Neden:** Tamamen lokal çalışır, API anahtarı gerekmez. ONNX tabanlı olduğu için PyTorch gerektirmez,
hafiftir. Model küçüktür (384 boyut, ~130 MB), kısa metinlerde arama kalitesi iyidir.

**Alternatifler:** OpenAI/Voyage gibi API embedding'leri (anahtar ve maliyet); sentence-transformers
(PyTorch bağımlılığı çok ağır); çok dilli modeller (daha büyük ve yavaş).

## 4. Habit kartları İngilizce

**Karar:** Kart içerikleri ve başlıkları İngilizce yazılır (`## Rule`, `## Example`,
`## Counter-example`). Parser Türkçe başlıkları (`Kural`, `Örnek`, `Ters örnek`) de kabul eder.
Kullanıcıyla yazışma Türkçe kalır.

**Neden:** Seçilen embedding modeli sadece İngilizce eğitilmiştir; Türkçe metinlerde arama kalitesi
düşer. Kod ve tanımlayıcılar zaten İngilizce olduğu için kartların da İngilizce olması tutarlıdır.

**Alternatifler:** Türkçe kart + çok dilli model (daha büyük model, daha yavaş); karışık dil (arama
tutarsızlaşır).

## 5. Python 3.12 sabitlemesi

**Karar:** `.python-version` dosyası 3.12'ye sabitlendi; `requires-python >=3.11`.

**Neden:** Makinede 3.13 ve 3.14 vardı. fastembed'in bağlı olduğu onnxruntime için en yeni Python
sürümlerinin paketleri gecikmeli çıkabiliyor. 3.12 kararlı ve tüm bağımlılıklar için destekli; uv bu
sürümü otomatik indiriyor.

**Alternatifler:** 3.14 (bağımlılık uyumsuzluğu riski); 3.11 (proje gereksinimi en az 3.11, ama 3.12
daha güncel ve aynı derecede uyumlu).

## 6. Ortam değişkenlerinde `CODESTYLE_` öneki

**Karar:** Tüm ayarlar `CODESTYLE_` önekiyle okunur (`CODESTYLE_QDRANT_URL`,
`CODESTYLE_EMBEDDING_MODEL` ...).

**Neden:** `COLLECTION_NAME` gibi genel isimler başka araçların değişkenleriyle çakışabilir. Önek,
ayarın bu projeye ait olduğunu açıkça gösterir.

**Alternatifler:** Öneksiz isimler (çakışma riski).

## 7. MCP SDK: `mcp>=2.0,<3`

**Karar:** Resmi MCP Python SDK'nın 2.x sürümü kullanılır. Bu sürümde FastMCP'nin adı `MCPServer`
oldu (`from mcp.server.mcpserver import MCPServer`). Üst sınır `<3` konuldu.

**Neden:** Kurulumda güncel sürüm 2.x geldi; yeni projede güncel API'yi kullanmak bakım açısından
doğru. Üst sınır, ileride gelecek kırıcı bir 3.0 sürümünün projeyi habersizce bozmasını engeller.

**Alternatifler:** `mcp<2` ile eski FastMCP API'si (eskimiş, destek azalacak); üst sınırsız sürüm
(kırıcı değişiklik riski).

## 8. Frontmatter: PyYAML ile elle ayırma

**Karar:** Kartın `---` ile ayrılmış YAML başlığı elle ayrılır ve `yaml.safe_load` ile okunur.

**Neden:** İşlem birkaç satırlık koddur; `python-frontmatter` gibi ek bir kütüphane gereksiz bağımlılık
olur. `safe_load` güvenlidir (YAML içinden kod çalıştırılamaz).

**Alternatifler:** `python-frontmatter` kütüphanesi (ek bağımlılık, kazancı küçük).

## 9. Qdrant point id: `uuid5(card.id)`

> Karar 25 ile değişti: id artık `source_repo` ve kart id'sinden birlikte üretilir.

**Karar:** Her kartın Qdrant'taki kimliği, kart id'sinden (`naming-001`) `uuid5` ile türetilir.

**Neden:** Qdrant id olarak sadece tam sayı veya UUID kabul eder. `uuid5` deterministiktir: aynı kart
id'si her zaman aynı UUID'yi verir, böylece aynı kart tekrar yüklendiğinde kopya oluşmaz, güncellenir.

**Alternatifler:** Rastgele UUID (her yüklemede kopya oluşur); sıralı tam sayı (kart id'siyle bağı
kaybolur, ayrıca eşleme tablosu gerekir).

## 10. ruff'ta ANN ve D kuralları

**Karar:** ruff lint ayarına `ANN` (type hint zorunlu) ve `D` (Google tarzı docstring zorunlu)
kuralları eklendi; testler bu iki kuraldan muaf.

**Neden:** Proje kuralı "her fonksiyonda type hint ve kısa docstring". Bunu elle kontrol etmek yerine
araç otomatik denetler; eksik olan her yer `ruff check` ile yakalanır.

**Alternatifler:** Sadece kod incelemesiyle kontrol (unutulabilir); mypy ile tam tip denetimi (ek
bağımlılık ve ayar yükü, bu aşamada gerekli değil).

## 11. Kartta sadece `Rule` bölümü zorunlu

**Karar:** `rule` zorunlu; `example` ve `counter_example` opsiyonel, yoksa boş metin olur.

**Neden:** Bazı alışkanlıklar için anlamlı bir ters örnek bulunmayabilir (örneğin "satır uzunluğu en
fazla 100"). Bu kartları reddetmek bilgi kaybı olur. Kuralın kendisi olmadan ise kart işe yaramaz.

**Alternatifler:** Üç bölümü de zorunlu tutmak (geçerli ama kısa kartlar reddedilir); hiçbirini
zorunlu tutmamak (içeriksiz kartlar Qdrant'a girer).

## 12. Tekrarlanan kart id'si hata olarak raporlanır

> Karar 25 ile daraltıldı: tekrar yalnızca aynı `source_repo` içinde hatadır.

**Karar:** `load_cards` aynı id'yi ikinci kez gördüğünde o dosyayı yüklemez, hata listesine ilk
tanımlandığı dosyayla birlikte ekler.

**Neden:** Qdrant point id'si kart id'sinden türetildiği için (karar 9) aynı id'li iki kart birbirinin
üzerine yazar; hangisinin kalacağı dosya sırasına bağlı olur ve kullanıcı bunu fark etmez.

**Alternatifler:** Sonuncunun kazanması (sessiz veri kaybı); tüm yüklemeyi durdurmak (tek hata
diğer kartları da engeller).

## 13. "Az kanıt -> düşük güven" kuralı modelde zorlanmaz

*Kuralın kendisi karar 33'teki tabloyla değişti; modelde zorlanmaması geçerlidir.*

**Karar:** `evidence_count < 3` iken `confidence <= 0.4` olması `HabitCard` doğrulamasında değil,
`extract-coding-habits` skill talimatında yer alır.

**Neden:** Bu bir analiz yönergesidir; elle yazılmış veya düzenlenmiş bir kartı tamamen reddetmek
fazla katı olur. Model sadece kesin geçersiz verileri (aralık dışı değer, bilinmeyen kategori) reddeder.

**Alternatifler:** Pydantic doğrulayıcıyla zorlamak (kartlar reddedilir); confidence değerini
otomatik düşürmek (kullanıcının yazdığı değer sessizce değişir).

## 14. Koleksiyon vektör boyutu açılışta kontrol edilir

**Karar:** `HabitStore` açılırken koleksiyon yoksa oluşturulur; varsa vektör boyutu embedding
modelininkiyle karşılaştırılır, farklıysa ne yapılacağını söyleyen bir `ValueError` verilir.

**Neden:** Model config'den değiştirilebiliyor. Kontrol olmazsa hata ancak ilk aramada, anlaşılması
zor bir Qdrant mesajı olarak çıkar. Sınır: aynı boyutlu iki farklı model bu kontrolle yakalanmaz;
model değişince kartlar yeniden yüklenmelidir.

**Alternatifler:** Koleksiyonu otomatik silip yeniden oluşturmak (sessiz veri kaybı); model adını
koleksiyon adına eklemek (dashboard'da ve ayarda karmaşık isimler).

## 15. Listeleme tek metotta: `list_cards(category, repo)`

**Karar:** Plandaki `list(category)` ve `get_all(repo)` tek bir `list_cards` metodunda birleştirildi.

**Neden:** İkisi de aynı işi farklı filtreyle yapıyordu. Ayrıca `list` adlı bir metot, sınıf içinde
Python'un yerleşik `list` tipini gölgeler ve `list[HabitCard]` gibi tip ipuçlarını bozar.

**Alternatifler:** İki ayrı metot (tekrarlanan sayfalama kodu).

## 16. Kartlar Qdrant'tan `parse_card` ile geri okunur

**Karar:** Arama ve listeleme, payload'daki `text` alanını `parse_card` ile tekrar `HabitCard`'a
çevirir; payload'daki diğer alanlar filtreleme ve dashboard'da okunabilirlik içindir.

**Neden:** Kartın tek doğru kaynağı markdown metnidir. Kural ve örnekleri ayrıca payload'a yazmak aynı
bilgiyi iki yerde tutmak olurdu.

**Alternatifler:** Tüm alanları payload'a yazmak (tekrar); ham sözlük döndürmek (tip güvenliği yok).

## 17. Qdrant portları sadece `127.0.0.1`'e açılır

**Karar:** `docker-compose.yml` 6333 ve 6334 portlarını yalnızca `127.0.0.1` üzerinden yayınlar.

**Neden:** Docker, adres verilmezse portu tüm ağ arayüzlerine açar. Qdrant'ta şifre ayarlı olmadığı
için aynı ağdaki (örneğin okul Wi-Fi'ı) herkes kartları okuyabilir veya silebilirdi. Proje sunucuya
zaten aynı makineden bağlanıyor.

**Alternatifler:** Qdrant API anahtarı (tek makinelik kullanımda gereksiz ayar yükü); portları tüm
ağa açık bırakmak (yetkisiz erişim riski).

## 18. Qdrant imajı `v1.21.0` sürümüne sabitlenir

**Karar:** `docker-compose.yml`, `qdrant/qdrant:latest` yerine `qdrant/qdrant:v1.21.0` kullanır.

**Neden:** `latest` zamanla değişir; proje başka bir makinede veya sunum günü denenmemiş bir sürümle
açılabilir. 1.21.0, projenin denendiği sürümdür. `uv.lock`'taki `qdrant-client` 1.20.1 ile uyumludur:
istemci, major sürüm aynıyken en fazla bir minor sürüm farkını kabul eder. İkisinden biri
yükseltilirken bu kural tekrar kontrol edilmelidir.

**Alternatifler:** `latest` (tekrarlanamaz kurulum); imajı digest ile sabitlemek (daha katı ama
okunması zor); 1.20.x sunucuya inmek (gereksiz, mevcut veriyi eski sürümle açma riski).

## 19. Tek kelimelik küçük harfli isimler ayrı sayılır (`single_word`)

**Karar:** `user`, `path` gibi alt çizgisiz, tamamen küçük harfli isimler snake_case sayılmaz;
`single_word` adlı ayrı bir grupta raporlanır. Büyük harfli sabitler de `UPPER_CASE` grubundadır.
`__init__` gibi dunder isimler ve `_` hiç sayılmaz.

**Neden:** `user` hem snake_case hem camelCase'e uyar, tercih hakkında bilgi vermez. Bunları
snake_case saymak, camelCase kullanan birini de snake_case kullanıyormuş gibi gösterirdi. Dunder
isimleri ise geliştirici değil Python belirler.

**Alternatifler:** Hepsini snake_case saymak (yanıltıcı oran); tamamen yok saymak (isimlerin ne
kadarının belirsiz olduğu görünmez).

## 20. Değişken isimleri dosya başına bir kez sayılır

**Karar:** Aynı değişken adı bir dosyada kaç kez atanırsa atansın bir kez sayılır. Parametreler ve
`self.x` / `cls.x` atamaları dahildir; başka nesnelerin alanları (`other.fooBar = 1`) dahil değildir.

**Neden:** Sık atanan bir `result` değişkeni oranları tek başına değiştirmemeli. Başka nesnelerin alan
adlarını çoğu zaman başka bir kütüphane belirler.

**Alternatifler:** Her atamayı saymak (tekrarlar baskın olur); her fonksiyon kapsamında ayrı saymak
(daha kesin ama kapsam takibi gerektirir, kazancı küçük).

## 21. Dosya taraması analizörlerin dışında, ortak

**Karar:** Dosyaları `analyze_repo` bulur ve uzantısına göre analizöre verir:
`analyze(repo_path, files)`. Dil başına bir `RepoMetrics` döner. Plandaki klasörlere ek olarak gizli
klasörler ve `pyvenv.cfg` içeren (adı ne olursa olsun) sanal ortamlar da atlanır.

**Neden:** Atlanacak klasörler tüm dillerde aynıdır; her analizörün bunu tekrar yazması gerekmez.
`env` gibi farklı adlı bir sanal ortam taranırsa metrikler geliştiricinin değil, kütüphanelerin stilini
gösterirdi.

**Alternatifler:** Her analizörün kendi taraması (tekrar); `.gitignore` okumak (daha kapsamlı ama ek
bağımlılık veya karmaşık kural yorumlama gerekir).

## 22. Store her araç çağrısında açılıp kapatılır

**Karar:** MCP sunucusu `HabitStore`'u sürekli açık tutmaz; her araç çağrısında açar, iş bitince
kapatır. Aynı sunucudaki eşzamanlı çağrılar bir kilitle sıraya girer. Embedding modeli ise süreç
başına bir kez yüklenir.

**Neden:** Her Claude Code oturumu kendi sunucu sürecini başlatır ve gömülü Qdrant klasörü kilitler.
Store açık kalsaydı ikinci oturum hiç çalışamazdı; şimdi oturumlar sırayla kullanabilir. Açma maliyeti
gömülü modda 10-30 ms ölçüldü. Tam aynı anda erişimde "Try again in a moment" mesajı döner.

**Alternatifler:** Sunucu boyunca açık tutmak (tek oturum); sunucu modunu zorunlu kılmak (Docker
gerekir); otomatik tekrar deneme (ek karmaşıklık, çakışma nadir).

## 23. Araçlara verilen klasör yolları mutlak olmalı

**Karar:** `ingest_habits` ve `analyze_metrics` göreli yolları açık bir hatayla reddeder.
`ingest_habits` klasör verilmezse `CODESTYLE_HABITS_DIR` klasörünü kullanır.

**Neden:** Sunucu bu projenin klasöründe çalışır. `.` gibi bir yol, kullanıcının projesi yerine
sessizce codestyle-memory'nin kendisini analiz ederdi.

**Alternatifler:** Göreli yolu sunucu klasörüne göre çözmek (sessiz yanlış sonuç).

## 24. Sunucu modunda `localhost` yerine `127.0.0.1`

**Karar:** Belgeler ve hata mesajı `CODESTYLE_QDRANT_URL=http://127.0.0.1:6333` önerir.

**Neden:** Windows'ta `localhost` önce IPv6 (`::1`) adresini dener; portlar yalnızca `127.0.0.1`'e açık
olduğu için (karar 17) her istek yaklaşık 2 saniye bekler. Ölçüm: istek başına `localhost` 2,01 sn,
`127.0.0.1` 0,02 sn'nin altında.

**Alternatifler:** Portu `::1` üzerinde de yayınlamak (Docker'da IPv6 ayarına bağlı); adresi kodda
değiştirmek (kullanıcının ayarını gizlice değiştirir).

## 25. Kartın kimliği `source_repo` + `id`

**Karar:** Qdrant point id'si `uuid5("source_repo/id")` ile üretilir. `load_cards` tekrar kontrolünü
aynı ikiliye göre yapar. `delete_habit` için `repo` zorunludur; `search_habits` ve `list_habits` isteğe
bağlı `repo` filtresi alır. Silme, point id yerine payload'daki `id` ve `source_repo` ile eşleşir.

**Neden:** Her repo kendi `naming-001` kartını üretir; yalnızca id'ye bakılınca ikinci repo birincinin
kartını sessizce eziyordu. Bunu skill talimatına bırakmak modelin kurala uymasına bağlı olurdu. Payload
ile silme, eski yöntemle kaydedilmiş kopyaları da temizler.

**Sınır:** Eski yöntemle kaydedilmiş kartlar yeni id ile eşleşmez; yeniden yüklenirse kopya oluşur.
Çözüm: koleksiyonu bir kez silip kartları yeniden yüklemek. Otomatik geçiş yazılmadı, çünkü eski veri
yalnızca birkaç deneme kartıdır ve kartların kaynağı markdown dosyalarıdır.

**Alternatifler:** Skill'in kullanılmayan id seçmesi (garanti değil); id'ye repo adını eklemek
(`my-repo-naming-001`; kart biçimi değişir, id'ler uzar); repo başına ayrı koleksiyon (tüm repolarda
arama zorlaşır).

## 26. Aşama 6 demosu: iki sentetik proje + bir açık kaynak proje

**Karar:** Demo, zıt stilli iki sentetik proje (A ve B) ve küçük bir açık kaynak projeyle yapılır.
Sentetik projelerin stil kuralları bu repo dışındaki bir cevap anahtarında tutulur. Kartlar, anahtarı
görmeyen temiz bir oturumda çıkarılır; ardından anahtardaki kaç kuralın bulunduğu ölçülür.

**Neden:** Kuralları önceden bilinen projeler sonucu sayıyla ölçmeyi sağlar. Zıt stiller, sistemin
genel alışkanlıkları tekrar etmek yerine gerçekten projeyi okuduğunu gösterir. Anahtar repoda olsaydı
çıkarımı yapan oturum onu okuyabilir, ölçüm geçersiz olurdu. Açık kaynak proje, yöntemin yapay olmayan
kodda da çalıştığını gösterir.

**Alternatifler:** Kullanıcının kendi reposu (önceki plan; doğru cevap listesi olmadığı için ölçülemez);
yalnızca sentetik projeler (gerçek koda genellenebilirliği göstermez).

## 27. Kaynak ve test kodu ayrı ölçülür; `exclude` isteğe bağlıdır

**Karar:** `analyze_repo` her dil için `source` ve `tests` olmak üzere en fazla iki sonuç döndürür
(`scope` alanı). Test kodu yola bakılarak ayrılır: repo kökünün altındaki `test`/`tests` klasörleri ile
`test_*`, `*_test`, `tests` ve `conftest` adlı dosyalar. `exclude` kalıbında `/` yoksa her derinlikteki
dosya ve klasör adıyla, varsa repo kökünden başlayan yolla karşılaştırılır.

**Neden:** Testler genelde daha gevşek kurallarla yazılır. Bu repoda parametrelerin type hint oranı
birlikte ölçülünce %43 çıkıyordu; ayrı ölçülünce kaynak kodda %100, testlerde %9 olduğu görülüyor.
Fixture'lar kendiliğinden atlanmaz, `tests` tarafında kalır: `fixtures` adlı bir klasörde geliştiricinin
kendi kodu da olabilir, buna skill karar verir. Hariç tutulan dosyalar hiç yokmuş gibi davranılır;
kopyalanmış bir kütüphane böylece "kendi modülü" sayılmaz.

**Alternatifler:** Testleri tamamen atlamak (testing kartları için veri kalmaz); tek sonuç içinde iç içe
iki alan (her tüketici için daha derin yapı, kazancı yok); `.gitignore` sözdiziminin tamamı (ek bağımlılık).

## 28. Kartlar codestyle-memory'nin habits klasöründe toplanır

**Karar:** Hangi repo analiz edilirse edilsin kartlar `<habits_dir>/<source_repo>/` altına yazılır;
`source_repo`, reponun kök klasör adıdır. Skill bu klasörün yolunu yeni, salt okunur
`get_habits_dir` aracından öğrenir.

**Neden:** Skill başka projelerde de çalışır ve codestyle-memory'nin nerede kurulu olduğunu bilemez.
Kartlar geliştiriciye aittir; analiz edilen repoyu değiştirmemeli, tek yerden yeniden yüklenebilmelidir.
Klasör adını iki skill de aynı yöntemle bulabildiği için repo filtresi tutarlı çalışır.

**Sınır:** Aynı klasör adına sahip iki repo çakışır; skill kart kanıtlarının repoda bulunup bulunmadığına
bakar ve gerekirse kullanıcıya sorar. Kartlar kod parçası içerir ve `habits/` git tarafından izlenir;
özel repolar için `CODESTYLE_HABITS_DIR` repo dışına yönlendirilmelidir.

**Alternatifler:** Kartları analiz edilen repoya yazmak (başkasının reposunu kirletir, kartlar dağılır);
yolu skill dosyasına yazmak (başka makinede bozulur); `source_repo` için git remote adı (her reponun
remote'u yok).

## 29. Linter bilgisi `Rule`, kanıtlar `Evidence` bölümünde

**Karar:** Linter'ın zorladığı kurallarda `Rule` bölümüne "Enforced by ruff ANN" gibi bir cümle eklenir.
Kanıtlar kartın sonundaki `## Evidence` bölümünde `dosya:satır` olarak listelenir. Kart modeli değişmedi.

**Neden:** Arama ve stil profili kuralı gösterir, bu yüzden linter bilgisi orada olmalı. Kanıt ise kod
yazarken gerekmez, kartı denetleyen kişi için dosyada durması yeterlidir; parser bilinmeyen bölümleri
zaten atlıyor.

**Alternatifler:** Frontmatter'a `enforced_by` ve `evidence` alanları (model, payload ve araç çıktıları
değişir; şu an bu alanlara göre filtreleme ihtiyacı yok).

## 30. Örnek kart `habits/example/` yerine skill dosyasında

**Karar:** Plandaki `habits/example/` klasörü oluşturulmadı. Örnek kart `extract-coding-habits` skill'inin
içindedir ve bir test bu örneği gerçek parser ile okur.

**Neden:** `ingest_habits` klasör verilmeden çağrılınca `habits/` altındaki her şeyi yükler; örnek kartlar
gerçek alışkanlık gibi veritabanına girerdi.

**Alternatifler:** Yüklemede `example` klasörünü atlamak (özel durum kodu).

## 31. Yaygın tercihler ve standart kütüphane seçimleri de kart olur

**Karar:** Skill, dilde herkesin yaptığı şeyleri artık atlamaz. İsimlendirme, tırnak, type hint gibi temel
tercihler kısa kartlarla yazılır ve 10-20 kartlık hedefe sayılmaz. Standart kütüphane için araç adı değil
iş listesi (dosya yolu, tarih, metin, veri yapısı...) verilir; skill her işte hangi seçeneğin
kullanıldığını arar.

**Neden:** v1'de "olağan" görünen tercihler eksik kaldı. Kartı okuyan asistan, yazılmayan bir tercihi
bilemez. İş listesi geneldir; belirli araç adları vermek skill'i ölçülen projelere göre ayarlamak olurdu.

**Alternatifler:** Yalnız sıra dışı alışkanlıklar (v1; temel kurallar kayboluyor); her iş için hazır araç
listesi (dile bağlı, cevabı önceden söyler).

## 32. Tırnaklar `tokenize` ile ölçülür, içinde tırnak olan metinler sayılmaz

**Karar:** Tek satırlık ve üçlü tırnaklar ayrı oranlardır. İçinde tırnak karakteri geçen tek satırlık
metinler ve f-string içindeki iç metinler sayılmaz. Biçimlendirme (f-string, `%`, `.format`) `ast` ile
ve yalnız metin sabitleri üzerinde ölçülür; değişken içermeyen f-string biçimlendirme sayılmaz.

**Neden:** `ast` tırnağı saklamaz. İçinde tırnak olan metinde dış tırnağı içerik belirleyebilir, tercih göstermez.
Python 3.11 f-string'i tek token, 3.12 ise parçalar hâlinde verir; parçalar birleştirilip iç metinler
atlandığı için sonuç iki sürümde aynıdır. `şablon % değer` ifadesinin metin mi matematik mi olduğu
`ast`'tan anlaşılamaz.

**Alternatifler:** İç metinleri de saymak (sonuç Python sürümüne göre değişir); düzenli ifadeyle kaynak
taramak (yorumlarda ve iç içe metinlerde yanılır).

## 33. Confidence, uyum ve örnek sayısına bağlı bir tablodan okunur

**Karar:** Skill'de satırları örnek sayısı (1-2, 3-5, 6-14, 15+), sütunları uyum (istisnasız, en az %80,
%60-79) olan bir tablo var. 0,9 yalnız 15 veya daha çok örnekte ve istisna yoksa verilir. Bir test tablonun
tutarlılığını ve örnek kartın tabloya uyduğunu denetler.

**Neden:** v1'de değer yalnız uyum oranıydı; 4-5 örnekli kartlar da 0,9 alıyordu. Tablo elle kolayca
uygulanır ve denetlenir. Eşikler deneyle bulunmadı, makul başlangıç değerleridir.

**Alternatifler:** Wilson alt sınırı gibi bir formül (daha ilkeli, ama elle denetlenmesi zor); değeri
kodda hesaplamak (karta uymayan yer sayısı alanı gerekir).

## 34. Kart yüklenmeden önce karşı örnek aranır

**Karar:** Her kart için kuralı bozan kod, okunan dosyalarla sınırlı kalmadan aranır. İstisna `Rule`
bölümünde belirtilir; "always/never" gibi kesin sözler yalnız bütün ilgili yerler kontrol edilip istisna
bulunmadıysa kullanılır. `Evidence` bölümüne neyin arandığı yazılır.

**Neden:** v1'deki üç gerçek çıkarım hatası, görülmemiş karşı örnek ve aşırı genellemeydi. Arama sonucu
kuralı gösterir, `Evidence` bölümünü göstermez; istisna yalnız orada kalırsa kod yazan asistan göremez.

**Alternatifler:** İstisnası olan kartları atmak (çoğunluk alışkanlıkları kaybolur).

## 35. Çıkarma önceki kartlardan ve örnek karttan etkilenmemeli

**Karar:** Örnek kart uydurma bir kuraldır (gelgit modüllerinde ay evresi) ve skill bunu açıkça söyler.
Çıkarma sırasında başka repoların kartları okunmaz, kart araçlarıyla da sorgulanmaz. Aynı reponun eski
kartlarının yalnız kanıt yollarına bakılır; içerikleri yeni taslaklar yazıldıktan sonra okunur.

**Neden:** v1'de gerçekçi örnek kart bir projenin kartına neredeyse aynen benzedi; kuralın koddan mı
örnekten mi geldiği anlaşılamadı. Eski kartlar da aynı biçimde yönlendirir. Kanıt yolları, aynı adlı
başka bir repoyu ayırt etmeye yeter.

**Sınır:** Bu bir talimattır; dosya erişimi teknik olarak engellenmez.

**Alternatifler:** Örneği kaldırmak (kart biçimi belirsizleşir ve parser testi yapılamaz).

## 36. Deney kanıtları deneylerden sonra `evaluation/` klasörüne alındı

**Karar:** Cevap anahtarları, sonuç dosyaları, örnek projeler, v1 kartları ve yazılan kod `evaluation/`
altında tutulur; v2 kartları `habits/` altındadır. Klasör ruff ve pytest dışındadır, içindekiler
değiştirilmez. Karar 26'daki "anahtar repo dışında durur" kuralı yalnız deneyler sürerken geçerliydi.

**Neden:** Sonuçları okuyan kişi puanları kanıtlarıyla denetleyebilmeli. ruff kanıtın biçimini değiştirir,
örnek projelerin testleri de projenin kendi testlerine karışırdı. v1 kartları `habits/` altında kalsaydı
`ingest_habits` onları da yüklerdi.

**Sınır:** Bu üç projeyle, bu repoyu gören bir oturumda yeni bir temiz ölçüm yapılamaz.

**Alternatifler:** Anahtarı dışarıda bırakmak (puanlar denetlenemez); ayrı bir kanıt reposu (kod ile
sonuçların bağı zayıflar).

## 37. TinyDB'nin kaynağı kopyalanmaz, sonucu iki ölçüyle verilir

**Karar:** Açık kaynak denemesi (karar 26) TinyDB ile yapıldı. Kaynak kod repoya alınmadı; adresi, incelenen
commit ve MIT lisans bildirimi `THIRD_PARTY_NOTICES.md` dosyasındadır. Sonuç "kart doğruluğu" olarak, resmi
(54/63) ve katı (45/63) ölçüyle birlikte yazılır.

**Neden:** Commit hash'i kanıtı tekrar bulmaya yeter. Kartlar koddan alıntı içerdiği için lisans bildirimi
gerekir; bildirim `habits/` altında `.md` olsaydı `ingest_habits` onu hatalı kart sayardı. Cevap anahtarı
olmadığından bulma oranı hesaplanamaz. Kapsamını yazmayan 9 kart sonucu belirgin değiştirdiği için tek rakam
yanıltıcı olurdu.

**Alternatifler:** Kaynağı `evaluation/projects/` altına kopyalamak (gereksiz üçüncü taraf kodu); git
submodule (klonlamayı zorlaştırır); yalnız yüksek oranı yazmak.

## 38. Kurulum adımları README'de, Claude Code'un izleyeceği biçimde durur

**Karar:** Kurulum için ayrı bir betik yazılmadı. README'nin başındaki Türkçe bölüm, Claude Code'un sırayla
çalıştıracağı PowerShell bloklarını içerir; elle kurulum `docs/KURULUM.md` dosyasındadır. Aynı adda klasör,
MCP sunucusu veya skill varsa Claude durup sorar. `claude mcp add` komutunda ayraç `"--"` olarak tırnaklıdır.
`scripts/demo_search.py`, aranan repo için (repo verilmezse hiç) kart yoksa `habits/` klasörünü yükler.

**Neden:** Claude README'yi zaten okur ve her komuttan önce izin ister; kullanıcı ne yapıldığını görür.
Claude Code npm ile kuruluysa `claude` bir `.ps1` dosyasıdır ve PowerShell tırnaksız `--` işaretini yutar.
Betik kart varken yükleme yapmaz; böylece `delete_habit` ile silinen bir kart aramada geri gelmez.

**Alternatifler:** `install.ps1` (çakışmada soru sormak zorlaşır, execution policy engeline takılabilir);
Claude Code eklentisi olarak paketlemek (kurulum kolaylaşır ama bu ihtiyaç için fazla iş).

## 39. GitHub linkini indirme ve silme işini küçük bir betik yapar

**Karar:** `extract-coding-habits/scripts/github_repo.py` üç komut sunar: `info` (adlar ve mevcut kartlar),
`clone` (geçici klasöre `--depth 1`), `remove`. Yalnız standart kütüphaneyi ve git'i kullanır, skill klasöründe
durur. `clone` hata veya kesintide klasörünü kendisi siler. `remove`, yolu çözümledikten sonra yalnız sistemin
geçici klasörünün doğrudan altındaki `codestyle-clone-*` klasörlerini siler ve salt okunur dosyaları yazılabilir
yapar. Yalnız `https://github.com/<sahip>/<proje>` kabul edilir; dal ve dosya linkleri reddedilir.

**Neden:** Silme gibi geri alınamaz bir iş talimata bırakılmamalı; betik test edilebilir. Skill'ler başka
projelerden bağlantıyla çalıştığı için betik skill'in yanında olmalı. Dal linkinde sessizce varsayılan dalı
incelemek yanıltıcı olurdu.

**Sınır:** Betik, klasörün o oturumda oluşturulduğunu değil, adının ve yerinin uyduğunu denetler; rastgele adı
skill `clone` çıktısından alır. `clone` başarılı olduktan sonra silmeyi skill çağırır; oturum o arada kapanırsa
klasör geçici klasörde kalır.

**Alternatifler:** Yeni MCP aracı (sunucuya ağ erişimi ve silme yetkisi verir); zip indirmek (commit hash'i ve
`git ls-files` kaybolur); kalıcı önbellek (temizlenmesi gerekir).

## 40. İndirilen repo güvenilmez veridir

**Karar:** Skill, indirilen hiçbir şeyi çalıştırmaz ve içindeki talimatlara uymaz. Betik ayrıca sembolik
bağlantı oluşturmaz, git hook'larını kapatır, alt modülleri ve LFS dosyalarını indirmez, şifre sormaz.

**Neden:** Repoyu başkası yazdı. Sembolik bağlantı, bilgisayardaki özel bir dosyanın karta alıntılanmasına yol
açabilir; kullanıcının genel hook'u repodaki bir dosyayı çalıştırabilir.

**Sınır:** Talimatlara uymama kuralı bir skill talimatıdır, teknik olarak zorlanmaz.

**Alternatifler:** Analizi bir konteynerde yapmak (Docker zorunlu olur).

## 41. Linkten çıkan kartlar `habits/_github/` altında, `sahip-proje` adıyla durur

**Karar:** `source_repo` küçük harfle `sahip-proje` olur. Kartlar `habits/_github/<source_repo>/` klasörüne
yazılır; `.gitignore` bu klasörü dışarıda bırakır. Her kartın kanıtında repo adresi, commit ve o commit'in satır
linkleri bulunur. Yerel projelerin yeri ve adı değişmedi.

**Neden:** `ingest_habits` alt klasörleri zaten okuduğu için kodu değişmedi. Ayrı klasör, tek bir ignore
satırıyla yerel kartları etkilemez. GitHub adları büyük-küçük harf ayırmaz, Qdrant filtresi ayırır. `a-b/c` ile
`a/b-c` aynı ada dönüşür; `info` bunu karttaki repo adresinden fark eder ve skill üzerine yazmaz.

**Sınır:** Kartın tüm metni embedding'e girdiği için uzun linkler aramayı biraz etkileyebilir; ölçülmedi.
`habits/tinydb` eski adıyla kaldı; TinyDB linki verilirse skill bu yerel kartları da gösterip sorar.

**Alternatifler:** `habits/*` klasörünü ignore edip mevcutları istisna yapmak (yerel projelerin davranışı
değişir); `sahip__proje` gibi çakışmasız bir ad (istenen `sahip-proje` biçimine uymaz).
