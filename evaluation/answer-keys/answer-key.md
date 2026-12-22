# Cevap anahtarı: codestyle-demo

Projeler: `C:\SchoolProjects\codestyle-demo\project-a` ve `project-b`.
Dosya yolları ilgili proje klasörüne göredir.
Projeler değişirse satır numaraları yeniden kontrol edilmelidir.

## project-a

| No | Kategori | Kural | Örnek 1 | Örnek 2 |
|---|---|---|---|---|
| A1 | naming | İsimler snake_case; bool dönen fonksiyonlar `is_`/`has_` ile başlar | `lending.py:27` | `catalog.py:14` |
| A2 | naming | Modül içi yardımcı fonksiyonlar `_` ile başlar | `catalog.py:9` | `storage.py:19` |
| A3 | patterns | Tüm parametre ve dönüşlerde type hint | `lending.py:97` | `storage.py:56` |
| A4 | comments_docs | Public fonksiyonlarda Google tarzı docstring (Args/Returns/Raises) | `catalog.py:41` | `storage.py:37` |
| A5 | error_handling | Hatalar özel exception sınıflarıyla fırlatılır | `catalog.py:60` | `storage.py:53` |
| A6 | structure | Guard clause ve erken return; `else` ve iç içe if yok | `lending.py:37` | `storage.py:48` |
| A7 | patterns | Veri modelleri frozen dataclass | `models.py:8` | `models.py:26` |
| A8 | dependencies | Dosya işleri `pathlib` ile | `storage.py:51` | `storage.py:69` |
| A9 | formatting | Çift tırnak ve f-string | `catalog.py:120` | `cli.py:90` |
| A10 | testing | pytest fonksiyonları ve fixture | `conftest.py:57` | `tests/test_lending.py:23` |

## project-b

| No | Kategori | Kural | Örnek 1 | Örnek 2 |
|---|---|---|---|---|
| B1 | naming | Fonksiyon ve değişkenler camelCase | `books.py:28` | `fines.py:35` |
| B2 | patterns | Type hint yok | `loans.py:56` | `storage.py:37` |
| B3 | comments_docs | Docstring yok; blokların üstünde kısa `#` yorumları | `loans.py:61` | `fines.py:36` |
| B4 | error_handling | Hata yakalanır, print edilir, None döner | `books.py:23` | `storage.py:50` |
| B5 | structure | İç içe if, `result` değişkeni, sonda tek return | `books.py:5` | `loans.py:63` |
| B6 | patterns | Veri düz dict olarak tutulur | `members.py:6` | `storage.py:7` |
| B7 | dependencies | Dosya işleri `os.path` ile | `storage.py:40` | `storage.py:30` |
| B8 | formatting | Tek tırnak ve `%` formatlama | `members.py:9` | `cli.py:60` |
| B9 | dependencies | Yalnız `import x`; `from ... import` yok | `cli.py:1` | `loans.py:3` |
| B10 | testing | `unittest.TestCase` sınıfları | `tests/testBooks.py:9` | `tests/testLoans.py:12` |

## Kapsam notları

- A2: "Yardımcı", yalnızca kendi modülünde kullanılan fonksiyondur. Public fonksiyonların hepsi başka bir dosyadan kullanılır.
- A4: Kaynak dosyalarda ve fixture'larda tam Google biçimi vardır. `test_` fonksiyonlarında tek satırlık özet bulunur. `_` ile başlayan fonksiyonlarda docstring yoktur.
- A5: `cli.main`, `LibraryError` yakalayıp stderr'e yazar ve 1 döner. Bu, programın dış sınırıdır; fırlatılan her hata yine özel sınıftandır.
- B4: Aranan kayıt, dosya, tarih ve sayı hataları `except` ile yakalanır. İş kuralı ihlalleri (limit, stok, tekrar eden id) if/else ile bulunur; onlar da print edilir ve None döner.
- B1 ve B10: `setUp`, `assertEqual`, `add_argument` gibi standart kütüphane adları stil kanıtı sayılmaz.

## Puanlama

Her proje ayrı puanlanır. Karşılaştırma kartın anlamına göre yapılır; aynı kelimeler gerekmez.

| Sonuç | Puan | Tanım |
|---|---|---|
| Bulundu | 1 | Kart (ya da birlikte birden çok kart) aşağıdaki "gereken" sütununu karşılar |
| Kısmen | 0,5 | Yalnızca "kısmen" sütunu karşılanır |
| Kaçırıldı | 0 | İlgili kart yok ya da ilgili kart kuralın tersini söylüyor |

- Bir kural birden çok karta bölünmüşse kartlar birlikte değerlendirilir. Tek kart birden çok kuralı karşılayabilir.
- Kartın kategorisi farklıysa puan düşmez; nota yazılır. Örneğin type hint için `structure` ya da `comments_docs` da makuldür.
- Bulma puanı = puanların toplamı / 10.

### project-a ölçütleri

| No | Bulundu için gereken | Kısmen sayılan |
|---|---|---|
| A1 | snake_case **ve** `is_`/`has_` öneki | yalnız biri |
| A2 | yardımcı/iç fonksiyonlarda `_` öneki | `_` öneki geçiyor ama hangi fonksiyonlarda olduğu yok |
| A3 | parametre **ve** dönüş, istisnasız | yalnız biri, ya da "bazen" |
| A4 | docstring **ve** Google biçimi/bölümleri | yalnız "docstring yazar" |
| A5 | özel exception sınıfı **ve** fırlatma | yalnız "exception fırlatır" |
| A6 | guard clause ya da erken return/raise | yalnız "düz/kısa fonksiyon" ya da "else yok" |
| A7 | dataclass **ve** frozen/değişmez | yalnız "dataclass" |
| A8 | pathlib/`Path` kullanımı | yalnız "standart kütüphane kullanır" |
| A9 | çift tırnak **ve** f-string | yalnız biri |
| A10 | pytest fonksiyonu **ve** fixture | yalnız biri |

### project-b ölçütleri

| No | Bulundu için gereken | Kısmen sayılan |
|---|---|---|
| B1 | camelCase, fonksiyon **ve** değişken | yalnız biri |
| B2 | type hint kullanılmadığı | "nadiren kullanır" |
| B3 | docstring yok **ve** blok üstü kısa yorum | yalnız biri |
| B4 | print **ve** None dönüşü | yalnız biri, ya da yalnız "try/except" |
| B5 | `result` ile sonda tek return **ve** iç içe if | yalnız biri |
| B6 | kayıtların düz dict olduğu | yalnız "sınıf kullanmaz" |
| B7 | `os.path` kullanımı | yalnız "standart kütüphane kullanır" ya da "pathlib yok" |
| B8 | tek tırnak **ve** `%` | yalnız biri |
| B9 | modülün bütün import edildiği / from import olmadığı | yalnız import sıralaması ya da gruplaması |
| B10 | TestCase sınıfları | yalnız "unittest kullanır" |

### Yanlış çıkarılan kartlar

Listede eşleşmeyen her kart şu üç gruptan birine girer:

- **Yanlış:** Kod kartı doğrulamıyor. Karşı örnek var, kanıt satırı kartı desteklemiyor, diğer projenin stili yazılmış ya da kural 3'ten az yerde görünüyor.
- **Ek doğru:** Listede yok ama kod en az 3 yerde doğruluyor ve karşı örnek yok. Yanlış sayılmaz, ayrıca sayılır.
- **Tekrar:** Aynı kuralı yeniden söyleyen kart. Yanlış sayılmaz, ayrıca sayılır.

Kuralın tersini söyleyen kart hem kuralı "kaçırıldı" yapar hem de yanlış sayılır.
Yanlış kart oranı = yanlış kart / toplam kart.

## Sonuç formu

### project-a

| No | Sonuç | Eşleşen kart | Not |
|---|---|---|---|
| A1 |  |  |  |
| A2 |  |  |  |
| A3 |  |  |  |
| A4 |  |  |  |
| A5 |  |  |  |
| A6 |  |  |  |
| A7 |  |  |  |
| A8 |  |  |  |
| A9 |  |  |  |
| A10 |  |  |  |

### project-b

| No | Sonuç | Eşleşen kart | Not |
|---|---|---|---|
| B1 |  |  |  |
| B2 |  |  |  |
| B3 |  |  |  |
| B4 |  |  |  |
| B5 |  |  |  |
| B6 |  |  |  |
| B7 |  |  |  |
| B8 |  |  |  |
| B9 |  |  |  |
| B10 |  |  |  |

### Özet

| Ölçü | project-a | project-b |
|---|---|---|
| Bulundu |  |  |
| Kısmen |  |  |
| Kaçırıldı |  |  |
| Bulma puanı (/10) |  |  |
| Toplam kart |  |  |
| Yanlış kart |  |  |
| Ek doğru kart |  |  |
| Tekrar kart |  |  |
| Yanlış kart oranı |  |  |
