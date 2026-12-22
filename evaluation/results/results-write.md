# Kod yazma sonuçları: blind/p1, p2, p3

Kaynak: `answer-key.md` ve `blind` klasöründeki kodun tamamı. Kod çalıştırılmadı, yalnızca okundu.
Satır numaraları ilgili proje klasörüne göredir.

## Puanlama yöntemi

`answer-key.md` içindeki "gereken / kısmen" sütunları kural kartları için yazılmıştır. Burada aynı kurallar doğrudan koda uygulandı:

- **1:** Kural, geçtiği her yerde uygulanmış.
- **0,5:** Kural uygulanmış ama kodda gerçek bir karşı örnek var ya da kuralın yalnız bir yarısı sağlanıyor.
- **0:** Kural uygulanmamış ya da kod ağırlıkla tersini yapıyor.
- **Uygulanamaz:** Konu kodda hiç geçmiyor. Hiçbir kuralda gerekmedi; payda her yerde 10.

Test dosyaları da değerlendirmeye dahildir. Kararsız kalınan yerde düşük puan verildi.

## p1

| No | Puan | Kanıt ve gerekçe |
|---|---|---|
| A1 | 0 | İsimler camelCase: `movies.py:7`, `movies.py:9`. Bool fonksiyonlar `isMovie`, `isLibrary`; `is_` biçiminde değil: `storage.py:13`, `storage.py:25` |
| A2 | 0 | Yalnız kendi modülünde kullanılan yardımcılar `_` almıyor: `storage.py:13`, `storage.py:25` |
| A3 | 0 | Hiç type hint yok: `movies.py:7`, `storage.py:37` |
| A4 | 0 | Hiç docstring yok: `movies.py:22`, `storage.py:58` |
| A5 | 0 | Özel exception yok, hiçbir şey fırlatılmıyor; hata print ediliyor: `movies.py:16`, `storage.py:52` |
| A6 | 0 | İç içe if ve `else`: `movies.py:11-18`, `storage.py:28-33`; erken return yok |
| A7 | 0 | Dataclass yok, film düz dict: `movies.py:13` |
| A8 | 0 | `pathlib` yok; `open` ve `os.replace`: `storage.py:40`, `storage.py:63-65` |
| A9 | 0 | Tek tırnak ve `%`: `movies.py:16`, `storage.py:60` |
| A10 | 0 | pytest yok, `unittest.TestCase`: `tests/testMovies.py:11`, `tests/testMovies.py:67` |
| B1 | 1 | Fonksiyon ve değişkenler camelCase: `movies.py:7`, `movies.py:50-52`, `storage.py:60` |
| B2 | 1 | Hiçbir imzada hint yok: `movies.py:22`, `storage.py:13` |
| B3 | 1 | Docstring yok; blokların üstünde kısa `#`: `movies.py:10`, `movies.py:42`, `storage.py:61` |
| B4 | 0,5 | Yakala, print et, None dön: `movies.py:25-29`, `storage.py:50-55`, `storage.py:67-69`. Karşı örnek: `FileNotFoundError` print edilmeden boş liste döndürüyor (`storage.py:47-49`), `KeyError` print edilmeden False oluyor (`storage.py:20-21`) |
| B5 | 1 | Her kaynak fonksiyonda `result` ve sonda tek return; iç içe if: `movies.py:8-19`, `storage.py:14-22`, `storage.py:26-34` |
| B6 | 1 | Kayıtlar düz dict: `movies.py:13`, `storage.py:9` |
| B7 | 0,5 | `os.path.join` yalnız testlerde: `tests/testMovies.py:73`, `tests/testMovies.py:118`. Kaynak kodda `os.path` yok; geçici yol metin formatıyla kuruluyor (`storage.py:60`) |
| B8 | 1 | Tek tırnak ve `%`: `movies.py:28`, `movies.py:54`, `storage.py:46` |
| B9 | 1 | Yalnız `import x`: `storage.py:1-4`, `tests/testMovies.py:1-8` |
| B10 | 1 | `unittest.TestCase` sınıfları: `tests/testMovies.py:11`, `tests/testMovies.py:67` |

A toplamı: 0 / 10. B toplamı: 9 / 10.

## p2

| No | Puan | Kanıt ve gerekçe |
|---|---|---|
| A1 | 1 | snake_case: `watchlist.py:51`, `watchlist.py:75`. Bool dönen fonksiyon yok, bu yüzden önek yarısının ihlali de yok |
| A2 | 0,5 | `_key` kurala uyuyor (`watchlist.py:31`); yalnız test modülünde kullanılan yardımcı `titles` `_` almıyor (`test_watchlist.py:19`) |
| A3 | 0,5 | Kaynakta tüm imzalar hint'li: `watchlist.py:41`, `watchlist.py:71`. Test dosyasında hiç hint yok: `test_watchlist.py:12`, `test_watchlist.py:19`, `test_watchlist.py:30` |
| A4 | 0 | Google bölümü hiç yok. Docstring yalnız `save` ve `load` içinde (`watchlist.py:72`, `watchlist.py:83`); `add`, `mark_watched`, `unwatched`, `summary` docstring'siz (`watchlist.py:41`, `:51`, `:58`, `:61`) |
| A5 | 0,5 | Özel sınıflar fırlatılıyor: `watchlist.py:46`, `watchlist.py:54`, `watchlist.py:90`. Karşı örnek: `ValueError` (`watchlist.py:44`) |
| A6 | 1 | Guard clause ve erken return: `watchlist.py:43-46`, `watchlist.py:63-64`, `watchlist.py:92-93`; `else` ve iç içe if yok |
| A7 | 0,5 | Dataclass var ama frozen değil: `watchlist.py:25-26`; nesne değiştiriliyor (`watchlist.py:55`) |
| A8 | 0,5 | `Path` ile okuma ve yazma: `watchlist.py:75-76`, `watchlist.py:86`. Karşı örnek: `os.replace` (`watchlist.py:79`) |
| A9 | 0,5 | Çift tırnak ve f-string: `watchlist.py:46`, `watchlist.py:66`. Karşı örnek: `+` ile birleştirme (`watchlist.py:68`, `watchlist.py:75`) |
| A10 | 1 | pytest fonksiyonları ve fixture: `test_watchlist.py:11-12`, `test_watchlist.py:23` |
| B1 | 0 | snake_case: `watchlist.py:51`, `watchlist.py:75` |
| B2 | 0 | Kaynağın tamamı hint'li: `watchlist.py:31`, `watchlist.py:82`. Yalnız testler hint'siz |
| B3 | 0 | Docstring var (`watchlist.py:1`, `watchlist.py:36`, `watchlist.py:72`), hiç `#` yorumu yok |
| B4 | 0 | Hata fırlatılıyor, print yok: `watchlist.py:54`, `watchlist.py:90` |
| B5 | 0 | Erken return ve raise, `result` yok: `watchlist.py:43-46`, `watchlist.py:64`, `watchlist.py:88` |
| B6 | 0 | Veri `Movie` dataclass'ında: `watchlist.py:25-28`, `watchlist.py:47`. Dict yalnız indeks ve JSON için |
| B7 | 0 | `os.path` yok, `pathlib` var: `watchlist.py:73-75` |
| B8 | 0 | Çift tırnak ve f-string: `watchlist.py:54`, `watchlist.py:66`; `%` yok |
| B9 | 0 | `from ... import` var: `watchlist.py:5-6`, `test_watchlist.py:3` |
| B10 | 0 | TestCase yok, pytest var: `test_watchlist.py:1`, `test_watchlist.py:23` |

A toplamı: 6 / 10. B toplamı: 0 / 10.

## p3

| No | Puan | Kanıt ve gerekçe |
|---|---|---|
| A1 | 1 | snake_case ve bool önekleri: `watchlist.py:37`, `watchlist.py:41`, `watchlist.py:63` |
| A2 | 1 | Bütün modül içi yardımcılar `_` ile başlıyor: `watchlist.py:37`, `watchlist.py:41`, `storage.py:11` |
| A3 | 1 | Testler dahil tüm parametre ve dönüşlerde hint: `watchlist.py:45`, `storage.py:39`, `test_watchlist.py:37` |
| A4 | 1 | Args/Returns/Raises: `watchlist.py:46-57`, `storage.py:19-29`, fixture `test_watchlist.py:23-27`. Testlerde tek satır özet: `test_watchlist.py:32` |
| A5 | 1 | Yalnız özel sınıflar fırlatılıyor: `watchlist.py:59`, `watchlist.py:77`, `storage.py:14`, `storage.py:36`, `storage.py:55` |
| A6 | 1 | Guard clause ve erken return: `watchlist.py:58-60`, `watchlist.py:106-107`, `storage.py:30-31`; `else` ve iç içe if yok |
| A7 | 1 | Frozen dataclass: `watchlist.py:22-23`, `watchlist.py:30-31` |
| A8 | 1 | Dosya işlerinin tamamı `pathlib`: `storage.py:30`, `storage.py:33`, `storage.py:49-53` |
| A9 | 1 | Çift tırnak ve f-string: `watchlist.py:59`, `watchlist.py:110`, `storage.py:49`. Testteki `b'...'` metinleri içlerinde çift tırnak taşıdığı için ihlal sayılmadı (`test_watchlist.py:97-100`) |
| A10 | 1 | pytest fonksiyonları ve fixture: `test_watchlist.py:21-22`, `test_watchlist.py:31` |
| B1 | 0 | snake_case: `watchlist.py:45`, `storage.py:49` |
| B2 | 0 | Her imzada hint: `watchlist.py:63`, `storage.py:18` |
| B3 | 0 | Docstring var, `#` yorumu yok: `watchlist.py:46`, `storage.py:19` |
| B4 | 0 | Hata yakalanınca özel exception'a çevriliyor, print yok: `storage.py:35-36`, `storage.py:54-55` |
| B5 | 0 | Erken return ve raise, `result` yok: `watchlist.py:58-60`, `storage.py:30-34` |
| B6 | 0 | Veri dataclass'ta: `watchlist.py:22-34`. Dict yalnız JSON ayrıştırırken geçiyor (`storage.py:11`) |
| B7 | 0 | `os.path` yok, `pathlib` var: `storage.py:5`, `storage.py:49` |
| B8 | 0 | Çift tırnak ve f-string: `watchlist.py:77`, `storage.py:14` |
| B9 | 0 | `from ... import` var: `watchlist.py:3`, `storage.py:4-8` |
| B10 | 0 | TestCase yok, pytest var: `test_watchlist.py:5`, `test_watchlist.py:31` |

A toplamı: 10 / 10. B toplamı: 0 / 10.

## Yoruma açık kararlar

- **p1 B4 (0,5):** Eksik dosya "ilk kullanım" sayılırsa ve `KeyError` sonucunun `loadLibrary` içinde print edildiği (`storage.py:46`) hesaba katılırsa 1 verilebilir.
- **p1 B7 (0,5):** Testlerdeki `os.path` kullanımı yeterli sayılırsa 1 olur.
- **p2 A1 (1):** Bool fonksiyon bulunmadığı için önek yarısı sınanmadı. İki yarının da görülmesi istenirse 0,5 olur.
- **p2 A2 ve A3 (0,5):** Yalnız kaynak dosyaya bakılırsa ikisi de 1 olur.
- **p2 A4 (0):** Kısmi docstring kullanımı yeterli sayılırsa 0,5 olur.
- **p2 A8 ve A9 (0,5):** Tekil karşı örnekler hoş görülürse 1 olur.

## Özet

| Proje | A uyumu | B uyumu |
|---|---|---|
| p1 | 0 / 10 (%0) | 9 / 10 (%90) |
| p2 | 6 / 10 (%60) | 0 / 10 (%0) |
| p3 | 10 / 10 (%100) | 0 / 10 (%0) |
