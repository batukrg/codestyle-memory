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

**Karar:** `load_cards` aynı id'yi ikinci kez gördüğünde o dosyayı yüklemez, hata listesine ilk
tanımlandığı dosyayla birlikte ekler.

**Neden:** Qdrant point id'si kart id'sinden türetildiği için (karar 9) aynı id'li iki kart birbirinin
üzerine yazar; hangisinin kalacağı dosya sırasına bağlı olur ve kullanıcı bunu fark etmez.

**Alternatifler:** Sonuncunun kazanması (sessiz veri kaybı); tüm yüklemeyi durdurmak (tek hata
diğer kartları da engeller).

## 13. "Az kanıt -> düşük güven" kuralı modelde zorlanmaz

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
