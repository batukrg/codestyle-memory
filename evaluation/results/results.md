# Sonuçlar: kod stili çıkarma deneyi

Puanlama tarihi: 2026-12-22. Ölçütler: `answer-key.md`.

50 kartın tam metni ve iki projenin bütün kaynak ve test dosyaları okundu. Sayılabilen iddialar (tırnak, f-string, yorum, type hint, `else`, `return`, import, satır uzunluğu) ayrıca salt okunur bir AST betiğiyle sayıldı. Ölçütler, kartlar, kod ve skill değiştirilmedi.

## Özet

| Ölçü | project-a | project-b |
|---|---|---|
| Bulundu | 7 | 9 |
| Kısmen | 3 | 1 |
| Kaçırıldı | 0 | 0 |
| **Bulma puanı (/10)** | **8,5** | **9,5** |
| Toplam kart | 25 | 25 |
| Anahtarla eşleşen kart | 12 | 14 |
| **Yanlış kart** | **7** | **3** |
| Ek doğru kart | 6 | 8 |
| Tekrar kart | 0 | 0 |
| Yanlış kart oranı | %28 | %12 |

"Yanlış" sayısı, anahtardaki tanımın harfiyen uygulanmasıyla bulundu: tek bir karşı örnek ya da 3'ten az yer yeterli. Yanlış sayılan kartların hiçbiri kodun genel stilinin tersini söylemiyor; ayrıntı "Yanlış kartların niteliği" bölümünde.

## project-a

| No | Sonuç | Eşleşen kart | Not |
|---|---|---|---|
| A1 | Kısmen (0,5) | naming-001 | `is_`/`has_` öneki açıkça var. snake_case hiçbir kartta kural olarak yazmıyor; naming-002 yalnız `<entity>_id` biçimini söylüyor. |
| A2 | Bulundu (1) | structure-001 (destek: comments_docs-001) | "Give module-internal functions a leading underscore": hem önek hem hangi fonksiyonlar olduğu var. Kategori farklı (`structure`). |
| A3 | Bulundu (1) | patterns-006 | Bütün parametreler ve dönüşler, `-> None` ve private fonksiyonlar dahil. 57 parametre ve 30 dönüş sayımla doğrulandı. |
| A4 | Bulundu (1) | comments_docs-001 | Public fonksiyonda docstring ve Google tarzı `Args`/`Returns`/`Raises`; private fonksiyonda docstring olmadığı da doğru. |
| A5 | Bulundu (1) | error_handling-001, error_handling-002 | Projenin kendi exception sınıfları ve bunların fırlatılması. 14 `raise` ifadesinin hepsi bu sınıfları kullanıyor. |
| A6 | Bulundu (1) | patterns-003 | Guard clause, `return`/`raise` ile erken çıkış, `else`/`elif` yok. Kategori farklı (`patterns`). |
| A7 | Bulundu (1) | patterns-001 | `@dataclass(frozen=True)` ve değişmezlik açık. |
| A8 | Kısmen (0,5) | dependencies-001 | Kuralın konusu "yalnız standart kütüphane". `pathlib` yalnızca bir örnek olarak geçiyor ("e.g. ... `json` and `pathlib` for storage"); `os.path` ya da `open` yerine seçildiği söylenmiyor. Kararsız kalındığı için düşük puan verildi. |
| A9 | Kısmen (0,5) | error_handling-003 | f-string yalnız hata mesajları için isteniyor. Çift tırnak hiçbir kartta yok; formatting-001 yalnız satır uzunluğunu anlatıyor. |
| A10 | Bulundu (1) | testing-005, testing-003 | Sınıfsız, modül düzeyinde test fonksiyonları ve pytest fixture'ları. |

Toplam: 7 × 1 + 3 × 0,5 = **8,5 / 10**

### Anahtarda olmayan kartlar (13)

| Kart | Karar | Kodla karşılaştırma |
|---|---|---|
| comments_docs-002 | Ek doğru | 6 modülün ve 13 sınıfın hepsinde noktayla biten tek satırlık docstring var. |
| comments_docs-003 | Ek doğru | 6 kaynak dosyada, `conftest.py`'de ve testlerde hiç `#` yorumu yok. |
| dependencies-002 | **Yanlış** | 26 importtan 24'ü uyuyor. Karşı örnekler: `cli.py:3` (`import sys`), `storage.py:3` (`import json`). Kart bunları kendisi de listeliyor, ama kural metni istisnasız. |
| error_handling-004 | **Yanlış** | Davranış doğru, ama yalnız 1 yerde var (`cli.py:116`); alt sınır 3. |
| formatting-001 | **Yanlış** | 88 karakterden uzun 8 satırın 7'si 100 sınırında kalıyor. Karşı örnek: `cli.py:93`, 102 karakter. |
| naming-002 | Ek doğru | 4 alan ve 13 parametrenin hepsi `<entity>_id`; yalın `id` yok. |
| patterns-002 | Ek doğru | 5 güncellemenin hepsi `replace` ile (`catalog.py:61`, `catalog.py:82`, `lending.py:159`, `lending.py:178`, `lending.py:180`). |
| patterns-004 | **Yanlış** | 14 ifadeden 12'si generator. Karşı örnekler: `lending.py:52` ve `lending.py:93` liste oluşturuyor. Kart bunları açıklıyor. |
| patterns-005 | **Yanlış** | Kural "use them in code and tests instead of literals" diyor. `tests/test_lending.py:37`, `MAX_ACTIVE_LOANS` yerine `range(3)` kullanıyor. Kart bu karşı örneği görmemiş; yalnız `cli.py:61`'i yazmış. |
| structure-002 | Ek doğru | Tarihe bağlı 9 fonksiyonun hepsi `today: date` alıyor; saat yalnız `cli.py:24`'te okunuyor. |
| testing-001 | Ek doğru | 19 testin hepsinde tek satırlık, tam cümle docstring var. |
| testing-002 | **Yanlış** | Adlandırma kısmı 10/10 doğru. "Add `match` when the same exception type has several causes" kısmı yanlış: `InvalidValueError` hem boş metinden (`catalog.py:11`) hem kopya sayısından (`catalog.py:58`) doğuyor, ama `tests/test_catalog.py:30` `match` kullanmıyor. Kart yalnız `BorrowingDeniedError`'a bakıp genellemiş. |
| testing-004 | **Yanlış** | 5 testten 4'ü uyuyor. Karşı örnek: `tests/test_storage.py:24` döngü kullanıyor. Kart bunu yazıyor. |

## project-b

| No | Sonuç | Eşleşen kart | Not |
|---|---|---|---|
| B1 | Bulundu (1) | naming-001 | camelCase; fonksiyon, değişken, parametre ve dict anahtarı. |
| B2 | Bulundu (1) | patterns-001 | "Omit type hints"; 31 fonksiyon ve 70 parametrede hiç yok. |
| B3 | Bulundu (1) | comments_docs-001 | Docstring yok ve ana bloğun hemen üstünde kısa `#` yorumu. |
| B4 | Bulundu (1) | error_handling-001, error_handling-002, error_handling-003 | Sırasıyla print, None dönüşü ve belirli hataların yakalanması; birlikte kuralın tamamını karşılıyor. |
| B5 | Bulundu (1) | structure-001, structure-002 | `result` ile sonda tek return ve iç içe `if`. |
| B6 | Bulundu (1) | structure-003 | "keep records as plain dicts and lists". Kategori farklı (`structure`). |
| B7 | Kısmen (0,5) | dependencies-002 | Yalnız "standart kütüphane kullanır" diyor. `os.path` hiçbir kuralda yok; sadece structure-001 ve testing-005'in örnek kodunda görünüyor. |
| B8 | Bulundu (1) | formatting-001, formatting-002 | Tek tırnak ve `%`. 121 metin ve 21 biçimlendirme sayımla doğrulandı. |
| B9 | Bulundu (1) | dependencies-001 | `import module`, `from ... import` yok; 16/16. |
| B10 | Bulundu (1) | testing-001 | `unittest.TestCase`'den türeyen sınıflar. |

Toplam: 9 × 1 + 1 × 0,5 = **9,5 / 10**

### Anahtarda olmayan kartlar (11)

| Kart | Karar | Kodla karşılaştırma |
|---|---|---|
| comments_docs-002 | Ek doğru | 37 yorumun hepsi kendi satırında, küçük harfle başlıyor ve noktasız. |
| naming-002 | Ek doğru | 6 modül düzeyi atamanın hepsi camelCase, UPPER_CASE yok. B1'e yakın, ama sabitleri ayrıca söylediği için tekrar sayılmadı. |
| naming-003 | **Yanlış** | Karşı örnekler: `countAvailable` ve `formatOverdue`'da fiilden sonra isim yok; `main` fiil + isim değil. "Yes/no functions `checkX`" kısmı tek fonksiyona dayanıyor (`loans.py:47`). |
| patterns-002 | Ek doğru | 19 `is not None` denetimi var; None olabilecek sonuçta truthiness kullanılmıyor. `loans.py:98` denetimsiz, ama oradaki kayıtlar `listOverdueLoans` içinde zaten elenmiş. |
| patterns-003 | Ek doğru | Koleksiyondan değer üreten 8 yerin hepsi `for`; comprehension, `sum`, `any` yok. |
| patterns-004 | Ek doğru | 3 yer: `fines.py:53`, `loans.py:31`, `books.py:34`; `+=`/`-=` yok. Sınırda: `books.py:34` artırma değil azaltma, ama alışkanlık aynı. |
| structure-004 | Ek doğru | `library` alan 22 fonksiyonun hepsinde ilk parametre. |
| testing-002 | Ek doğru | 6 modül, 6 test dosyası, 6 sınıf; 20 test metodunun hepsi camelCase. |
| testing-003 | **Yanlış** | 20 testten 19'u uyuyor. Karşı örnek: `tests/testStorage.py:31`, yorumdan önce bir ifade var. Kart bunu yazıyor. |
| testing-004 | Ek doğru | 13 hata denetiminin hepsi çıktıyı yakalıyor, None'ı ve mesajı denetliyor. |
| testing-005 | **Yanlış** | Davranış doğru, ama yalnız 2 yerde var; alt sınır 3. |

## Yanlış kartların niteliği

| Neden | project-a | project-b |
|---|---|---|
| Kartın kendisinin yazdığı istisna (çoğunluk alışkanlığı doğru) | dependencies-002, formatting-001, patterns-004, testing-004 | testing-003 |
| 3'ten az yer (kartların güveni zaten 0,4) | error_handling-004 | testing-005 |
| Kartın görmediği karşı örnek ya da aşırı genelleme | patterns-005, testing-002 | naming-003 |

Asıl çıkarım hatası son satırdaki 3 karttır (project-a: 2, project-b: 1). Diğer 7 kart, skill ile anahtarın eşikleri farklı olduğu için yanlış sayıldı: skill %60 uyumu yeterli görüyor (`SKILL.md:69-71`) ve 3'ten az kanıtlı karta düşük güvenle izin veriyor (`SKILL.md:119-120`); anahtar ikisini de yanlış sayıyor.

## Kısmen bulunan kurallar: skill'deki olası nedenler

Kaçırılan kural yok. Nedenler skill metninden yapılan çıkarımdır; çıkarma oturumunun kaydı incelenmedi.

| Kural | Eksik kısım | Olası neden |
|---|---|---|
| A1 | snake_case | `SKILL.md:70-71`, "nearly all code in the language does it" olan alışkanlıkları atlatıyor. snake_case Python'da varsayılan olduğu için elenmiş olmalı. Ölçüm eksikliği değil: `analyze_metrics` snake_case'i sayıyor. project-b'de camelCase varsayılana aykırı olduğu için bulundu. |
| A8 | pathlib tercihi | `SKILL.md:114`, `dependencies` için "standard library versus packages" ayrımını öne çıkarıyor; standart kütüphane içindeki seçenekleri (`pathlib` / `os.path`) sormuyor. Bu yüzden seçim, genel "standart kütüphane" kartının içinde örnek olarak kalmış. |
| A9 | Çift tırnak ve genel f-string | `quotes`, `SKILL.md:115`'te yalnız kategori açıklamasında geçiyor; her konunun denetlenmesini isteyen bir adım yok. `analyze_metrics` tırnak ve metin biçimlendirmeyi ölçmüyor, projede linter ayarı da yok. Çift tırnak ve f-string "olağan" sayılıp `SKILL.md:70-71` ile elenmiş de olabilir; project-b'de tek tırnak ve `%` bulundu. |
| B7 | `os.path` | A8 ile aynı neden. Skill, aynı işi yapan standart araçlar arasındaki seçimi ayrı bir alışkanlık olarak aramayı istemiyor. |

Ortak etken: Skill 10-25 kart hedefliyor (`SKILL.md:69`) ve iki proje de tam 25 kartta durmuş. Kart seçimi için öncelik sırası verilmediğinden, dar kapsamlı kartlar (ör. error_handling-004, testing-005) yer kaplarken temel kurallar dışarıda kalmış olabilir.

## Puanı etkileyen notlar

- **A8 en tartışmalı karar.** "`pathlib` for storage" ifadesi "bulundu" için yeterli sayılırsa project-a 9,0 olur. A9'da ise yalnız hata mesajlarını kapsayan f-string kuralı yetersiz sayılırsa puan 0,5 düşer. Makul aralık 8,0-9,0.
- **Skill örneği sızıntısı:** `SKILL.md:77`'deki örnek kartın başlığı ("Chain low-level errors into a domain exception"), project-a error_handling-001 ile birebir aynı. `SKILL.md:116` da dataclass ve early return'ü örnek veriyor. Kartlar kodla doğrulandı, ama A5, A6 ve A7'nin bulunmasını skill'deki örnekler kolaylaştırmış olabilir.
