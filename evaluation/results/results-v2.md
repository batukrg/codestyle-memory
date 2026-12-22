# Sonuçlar v2: codestyle-eval-v2

- Kartlar: `C:\SchoolProjects\codestyle-eval-v2\habits\project-a` (51 kart) ve `project-b` (50 kart)
- Kaynak kod: `C:\SchoolProjects\codestyle-demo`
- Ölçütler: `answer-key.md`, değiştirilmeden kullanıldı
- Tarih: 2026-12-22
- Bütün kartların tam metni okundu. Satır uzunluğu, tırnak, yorum, type hint, docstring, `else`, `return` ve benzeri sayılabilir iddialar ayrıca bir `ast`/`tokenize` betiğiyle denetlendi.

## Kart sınıflamasında uygulanan yorum

Anahtar şu sınır durumlarını ayrıntılı tanımlamıyor. İki projede de aynı yorum uygulandı:

1. Kartın kendisinin yazdığı istisna karşı örnek sayılmaz. Yazılmamış istisna karşı örnektir.
2. Ana fikri doğru olsa da kartın somut bir talimatı kodla çelişiyorsa kart yanlıştır.
3. Kapsamını (ör. "6 source modules") açıkça yazan kart o kapsamda, yazmayan kart testler dahil bütün projede denetlenir.
4. Koddaki doğru bir gözlem 3'ten az yerde görünüyorsa anahtar gereği yanlıştır.

## project-a

| No | Sonuç | Eşleşen kart | Not |
|---|---|---|---|
| A1 | Bulundu | naming-001, naming-002, naming-007 | Fonksiyon ve değişkenlerde snake_case; bool fonksiyonlarda `is_`/`has_` |
| A2 | Bulundu | naming-006 | Yalnız kendi modülünde kullanılan fonksiyona `_` öneki |
| A3 | Bulundu | patterns-001 | Her parametre ve her dönüş, istisnasız (57/57 ve 30/30) |
| A4 | Bulundu | comments_docs-003 | Google tarzı docstring; `Args:`, `Returns:`, `Raises:` |
| A5 | Bulundu | error_handling-001, error_handling-002 | Özel sınıflar ve bunların fırlatılması. 001 "6 of 6" diyor, taban sınıf dışında 7 sınıf var; kural etkilenmiyor |
| A6 | Bulundu | patterns-007 | Özel durumda erken return/raise, `else` yok. Kategori farklı (`patterns`) |
| A7 | Bulundu | patterns-003 | `@dataclass(frozen=True)` |
| A8 | Bulundu | patterns-009 | `pathlib.Path` ve metotları. Kategori farklı (`patterns`) |
| A9 | Bulundu | formatting-001, formatting-002 | Çift tırnak ve f-string |
| A10 | Bulundu | testing-001, testing-004 | pytest fonksiyonları ve `conftest.py` içinde fixture |

Eşleşen kart sayısı: 15.

### Yanlış kartlar (6)

| Kart | Neden |
|---|---|
| dependencies-001 | İstisna olarak yalnız `json` ve `sys` veriyor, oysa `conftest.py:6` ve dört test dosyası `import pytest` kullanıyor. |
| error_handling-004 | Yerleşik hatanın "aynı fonksiyonda" yakalandığını söylüyor, oysa `storage.py:16` ve `storage.py:21-24` hataları yakalamıyor; bunlar `load_library` içinde çevriliyor. |
| error_handling-006 | Davranış doğru ama yalnız 1 yerde var (`cli.py:116`), 3 yer sınırının altında. |
| patterns-005 | Yazmadığı bir karşı örnek var: `tests/test_catalog.py:26` `Book` kayıtlarını liste içinde topluyor. |
| patterns-011 | Yalnız 2 yerde görünüyor (`cli.py:41`, `cli.py:52`), 3 yer sınırının altında. |
| testing-002 | Reddedilen girdi için `rejects` adını şart koşuyor, oysa geçersiz tarih ve sayıyı sınayan test `test_failed_command_reports_error` adını taşıyor (`tests/test_cli.py:33`). |

### Ek doğru kartlar (29)

| Kart | Kodla karşılaştırma |
|---|---|
| comments_docs-001 | 6 kaynak modülün hepsi tek satırlık docstring ile başlıyor |
| comments_docs-002 | 13 sınıfın hepsinde tek satırlık docstring var |
| comments_docs-004 | 12 özel fonksiyonun hiçbirinde docstring yok |
| comments_docs-005 | Projede hiç `#` yorumu yok |
| comments_docs-006 | 5 bool fonksiyonun hepsi "Tell whether" ve "True if" kullanıyor |
| dependencies-002 | Standart kütüphane önce, proje sonra; gruplar sıralı |
| dependencies-003 | Uygulama kodundaki 14 dış importun hepsi standart kütüphaneden |
| error_handling-003 | 14 `raise` ifadesinin hepsinde noktasız f-string mesajı var |
| error_handling-005 | 5 `except` bloğunun hepsi adlandırılmış tür ve `as error` kullanıyor |
| formatting-003 | 100 karakteri aşan tek satır `cli.py:93`; kart bunu istisna olarak yazmış |
| formatting-004 | Öğe başına bir satıra bölünen yapıların hepsinde sonda virgül var; üreteç istisnası yazılmış |
| naming-003 | 4 sabit `lending.py:10-13` içinde UPPER_CASE |
| naming-004 | 13 sınıfın hepsi PascalCase |
| naming-005 | 6 kaynak modülün hepsi tek küçük harfli kelime |
| naming-008 | 4 kimlik alanının hepsi `book_id`/`member_id` biçiminde |
| patterns-002 | Yerleşik generic türler ve `X \| None`; `Optional`/`List` yok |
| patterns-004 | 5 kayıt değişikliğinin hepsi `replace` ile yeni nesne döndürüyor |
| patterns-006 | Süzme ve dönüştürme işleri comprehension/üreteç ile; `append` yok |
| patterns-008 | 9 fonksiyonda `today` son parametre; `date.today()` yalnız `cli.py:24` |
| patterns-010 | `date`, `timedelta`, `fromisoformat`; `strptime` yok |
| structure-001 | En uzun fonksiyon 27 satır |
| structure-002 | Özel fonksiyonu olan 4 modülün hepsinde bunlar üstte |
| structure-003 | Dosya erişimi yalnız `storage`, `print` yalnız `cli` içinde |
| structure-004 | `library` alan 19 fonksiyonun hepsinde ilk parametre |
| testing-003 | 19 testin hepsinde nokta ile biten tek satırlık docstring var |
| testing-005 | 11 `pytest.raises` bloğunun hepsinde tek çağrı ve özel sınıf var |
| testing-006 | 4 parametrize testi var; döngülü tek istisna kartta yazılmış |
| testing-008 | Fonksiyon içeren 4 modülün her birinin bir test dosyası var |
| testing-009 | Testlerde mock ve monkeypatch yok |

### Tekrar kartlar (1)

| Kart | Neden |
|---|---|
| testing-007 | patterns-001'deki (A3) type hint kuralını testler için yeniden söylüyor |

## project-b

| No | Sonuç | Eşleşen kart | Not |
|---|---|---|---|
| B1 | Bulundu | naming-001, naming-002 | Fonksiyon, değişken ve parametrelerde camelCase |
| B2 | Bulundu | structure-001 | Parametre ve dönüşte type hint yok. Kategori farklı (`structure`) |
| B3 | Bulundu | comments_docs-001, comments_docs-002, comments_docs-003 | Docstring yok; adımın hemen üstünde tek kısa satır yorum |
| B4 | Bulundu | error_handling-001 | Hata `print` edilir, `None` döner |
| B5 | Bulundu | structure-002, structure-004 | Sonda tek `return result`; iç içe `if`, `and` istisnaları yazılmış |
| B6 | Bulundu | patterns-001 | Kayıtlar düz dict |
| B7 | Bulundu | patterns-008 | `os` ve `os.path`. Kategori farklı (`patterns`) |
| B8 | Bulundu | formatting-001, formatting-002 | Tek tırnak ve `%` |
| B9 | Bulundu | dependencies-001 | Bütün modül import edilir, `from ... import` yok |
| B10 | Bulundu | testing-001 | Modül başına bir `unittest.TestCase` sınıfı |

Eşleşen kart sayısı: 15.

### Yanlış kartlar (5)

| Kart | Neden |
|---|---|
| error_handling-002 | `None` alan fonksiyonun `None` döndürdüğünü söylüyor, oysa `fines.py:52` ve `loans.py:41` `None` değerini atlayıp toplam ya da liste döndürüyor. |
| patterns-009 | `json.load`/`json.dump` ile dosya okuma-yazma yalnız 2 yerde var (`storage.py:15`, `storage.py:45`), 3 yer sınırının altında. |
| patterns-010 | Yalnız 1 yerde görünüyor (`cli.py:26`), 3 yer sınırının altında. |
| testing-008 | Test verisinin proje fonksiyonlarıyla kurulduğunu istisnasız söylüyor, oysa `tests/testFines.py:14` ödünç kaydını elle dict olarak yazıyor. |
| testing-010 | Yalnız 2 yerde görünüyor (`tests/testCli.py:13`, `tests/testStorage.py:14`), 3 yer sınırının altında. |

### Ek doğru kartlar (30)

| Kart | Kodla karşılaştırma |
|---|---|
| dependencies-002 | Import gruplarının hepsi ayrık ve alfabetik |
| dependencies-003 | 7 dış importun hepsi standart kütüphaneden |
| error_handling-003 | 9 kontrol mesajından 8'i `else` içinde; `loans.py:21` istisnası yazılmış |
| error_handling-004 | 6 `except` bloğunun hepsi adlandırılmış tür kullanıyor |
| formatting-003 | 100 karakteri aşan satır yok; bölünen ifadeler birleşince 100'ü aşıyor |
| formatting-004 | Çok satırlı 4 dict'in hepsinde sonda virgül var |
| formatting-005 | Hiçbir fonksiyonun içinde boş satır yok |
| naming-003 | Modül düzeyindeki 6 sabitin hepsi camelCase |
| naming-004 | Kayıt anahtarları camelCase (`bookId`, `dueOn`) |
| naming-005 | 6 kaynak modülün hepsi tek küçük harfli kelime |
| naming-006 | 31 fonksiyondan 30'u fiille başlıyor; `main` istisnası yazılmış |
| naming-007 | 10 döngünün hepsinde tam kelime var. `cli.py:28`'deki `argumentNames` çoğul, çünkü öğenin kendisi bir liste |
| naming-008 | Yalnız kendi modülünde kullanılan fonksiyonlarda `_` yok |
| patterns-002 | Dict okumaları köşeli parantezle; `.get()` yok |
| patterns-003 | Comprehension, `sum`, `any`, `break` ve `continue` yok |
| patterns-004 | `books.py:34`, `fines.py:53`, `loans.py:31`; `+=` yok |
| patterns-005 | 7 komutun hepsi aynı imzalı `run...` fonksiyonu |
| patterns-006 | Hata dışındaki tek `print` `cli.py:116`, `main` içinde |
| patterns-007 | 4 tarih dönüşümünün hepsi ISO biçiminde |
| structure-003 | `None` dönebilen 21 fonksiyonun hepsi `result = None` ile başlıyor |
| structure-005 | 6 sabitten 5'i importların altında; `cli.py:94` istisnası yazılmış |
| structure-006 | Veriyle çalışan 22 fonksiyonda `library` ilk parametre |
| structure-007 | 15 fonksiyonda `today` son parametre |
| testing-002 | 6 test dosyasının hepsi `test<Module>.py` |
| testing-003 | 20 test metodunun hepsi camelCase ve davranışı adlandırıyor |
| testing-004 | 6 test sınıfının hepsinde `setUp` var |
| testing-005 | 26 metottan 25'i yorumla açılıyor; `testStorage.py:31` istisnası yazılmış |
| testing-006 | Çıktı denetleyen 14 testin hepsi `redirect_stdout` kullanıyor |
| testing-007 | 59 doğrulamanın hepsi `self.assert...` |
| testing-009 | Testlerdeki 9 tarihin hepsi sabit |

### Tekrar kartlar (0)

Yok.

## Özet

| Ölçü | project-a | project-b |
|---|---|---|
| Bulundu | 10 | 10 |
| Kısmen | 0 | 0 |
| Kaçırıldı | 0 | 0 |
| Bulma puanı (/10) | 10 (1,00) | 10 (1,00) |
| Toplam kart | 51 | 50 |
| Eşleşen kart | 15 | 15 |
| Yanlış kart | 6 | 5 |
| Ek doğru kart | 29 | 30 |
| Tekrar kart | 1 | 0 |
| Yanlış kart oranı | %11,8 | %10,0 |

### Yanlış kartların türü

| Tür | project-a | project-b |
|---|---|---|
| 3'ten az yerde görünüyor | error_handling-006, patterns-011 | patterns-009, patterns-010, testing-010 |
| Karşı örnek var | dependencies-001, error_handling-004, patterns-005, testing-002 | error_handling-002, testing-008 |

Karşı örnekli altı kartta ana fikir doğrudur; yanlış olan bir yan talimat ya da eksik bırakılmış bir istisnadır. Yalnız ana fikre bakan daha yumuşak bir yorumda bu kartlar ek doğruya geçer; yanlış kart sayısı project-a'da 2, project-b'de 3 olur. Hiçbir kart diğer projenin stilini yazmıyor ve hiçbir kart anahtardaki bir kuralın tersini söylemiyor.

## Önceki sonuçla karşılaştırma

Bu bölüm, yukarıdaki puanlar kesinleştikten sonra `results.md` açılarak eklendi. v2 puanları ve kart kararları değiştirilmedi.

| Ölçü | project-a v1 | project-a v2 | Fark | project-b v1 | project-b v2 | Fark |
|---|---|---|---|---|---|---|
| Bulundu | 7 | 10 | +3 | 9 | 10 | +1 |
| Kısmen | 3 | 0 | -3 | 1 | 0 | -1 |
| Kaçırıldı | 0 | 0 | 0 | 0 | 0 | 0 |
| Bulma puanı (/10) | 8,5 | 10 | +1,5 | 9,5 | 10 | +0,5 |
| Toplam kart | 25 | 51 | +26 | 25 | 50 | +25 |
| Eşleşen kart | 12 | 15 | +3 | 14 | 15 | +1 |
| Yanlış kart | 7 | 6 | -1 | 3 | 5 | +2 |
| Ek doğru kart | 6 | 29 | +23 | 8 | 30 | +22 |
| Tekrar kart | 0 | 1 | +1 | 0 | 0 | 0 |
| Yanlış kart oranı | %28 | %11,8 | -16,2 puan | %12 | %10,0 | -2,0 puan |

### Puanı değişen kurallar

| Kural | v1 | v2 | v2'de eksiği kapatan kart |
|---|---|---|---|
| A1 | Kısmen (snake_case yoktu) | Bulundu | naming-001, naming-002 |
| A8 | Kısmen (`pathlib` yalnız örnekti) | Bulundu | patterns-009 |
| A9 | Kısmen (çift tırnak yoktu, f-string yalnız hata mesajları içindi) | Bulundu | formatting-001, formatting-002 |
| B7 | Kısmen (`os.path` kuralı yoktu) | Bulundu | patterns-008 |

### Yanlış kart sayıları doğrudan karşılaştırılamaz

İki puanlama, kartın kendi yazdığı istisnayı farklı ele aldı: v1 bunu karşı örnek saydı, v2 saymadı. Bulma puanı bundan etkilenmez, yanlış kart sayısı etkilenir. Aynı yorumla bakıldığında:

| Yazılmış istisnanın yorumu | project-a v1 | project-a v2 | project-b v1 | project-b v2 |
|---|---|---|---|---|
| Karşı örnek sayılır (v1'in yorumu) | 7/25 (%28) | 8/51 (%15,7) | 3/25 (%12) | 9/50 (%18) |
| Karşı örnek sayılmaz (v2'nin yorumu) | 3/25 (%12) | 6/51 (%11,8) | 2/25 (%8) | 5/50 (%10) |

- v1'in yorumunda v2'ye eklenen yanlış kartlar: project-a'da formatting-003 ve testing-006; project-b'de error_handling-003, naming-006, structure-005 ve testing-005.
- v2'nin yorumundaki v1 sayıları, `results.md` içindeki "Yanlış kartların niteliği" tablosundan hesaplandı. v1 kartları yeniden okunmadığı için bu sayılar yaklaşıktır.

### Değerlendirme

- Bulma puanı iki projede de yükseldi; v1'de kısmen bulunan dört kuralın dördü de artık kendi kartında açıkça yazıyor.
- Bedeli kart sayısının iki katına çıkması. Artışın çoğu ek doğru kartlardan geliyor.
- Yanlış kart oranının düştüğü kesin değil. project-a'da ilk yorumda belirgin düşüş var, ikincisinde oran neredeyse aynı. project-b'de iki yorumda da oran biraz yükseliyor.
- Her sürüm için tek çalıştırma var; küçük farklar rastlantı olabilir.
