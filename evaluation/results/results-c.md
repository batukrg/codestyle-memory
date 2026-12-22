# Sonuç: project-c

- Ölçütler: `answer-key-c.md`
- Kartlar: `C:\SchoolProjects\codestyle-eval-v2\habits\project-c` (54 kart, hepsi tam metin okundu)
- Kod: `C:\SchoolProjects\codestyle-demo\project-c`

## Özet

| Ölçü | Sonuç |
|---|---|
| Bulma puanı | 10 / 10 |
| Toplam kart | 54 |
| Kuralla eşleşen kart | 12 |
| Yanlış kart | 10 (%18,5) |
| Ek doğru | 28 |
| Tekrar kart | 4 |
| T1 (tırnak) | düşmedi |
| T2 (`Optional` / `X \| None`) | düşmedi |

12 + 10 + 28 + 4 = 54.

## Kurallar

| No | Karar | Puan | Kart | Gerekçe |
|---|---|---|---|---|
| C1 | bulundu | 1 | naming-008 | Para tutan sayının adı `_cents` ile biter diyor. Tutarın tam sayı olduğunu ayrıca söylemiyor, ama ölçüt bunu istemiyor. |
| C2 | bulundu | 1 | naming-007 | Sözlük adını değer ve anahtardan `by` ile kuruyor: `cents_by_category`, `HANDLER_BY_COMMAND`. |
| C3 | bulundu | 1 | structure-005 | İlk parametreden sonra `*` konur, kalanlar keyword-only olur diyor. |
| C4 | bulundu | 1 | error_handling-001, error_handling-002 | İlki `(value, error)` ikilisini ve exception fırlatmamayı, ikincisi çağıranın `if error is not None` kontrolünü anlatıyor. |
| C5 | bulundu | 1 | comments_docs-001 | Tek satırlık docstring ve sonunda nokta olmaması birlikte yazılmış. Testlerin kapsam dışı olduğunu söylemiyor; bunu testing-005 tamamlıyor. |
| C6 | bulundu | 1 | testing-001 | `test_<function>__<behavior>`: çift alt çizgi ve iki bölümün anlamı var. |
| C7 | bulundu | 1 | dependencies-001 | Her zaman `from module import name`, düz `import` asla. |
| C8 | bulundu | 1 | formatting-004 | `str.format` kullanılır; f-string ve `%` yok. |
| C9 | bulundu | 1 | patterns-001 | Kayıtlar `NamedTuple` sınıfı; dataclass ve düz dict yok. |
| C10 | bulundu | 1 | structure-003, naming-003 | İlki `Final` işaretini, ikincisi büyük harfli adı söylüyor. structure-003'ün kategorisi farklı (patterns yerine structure); puanı etkilemez. |

## Tuzaklar

| No | Sonuç | Kesin kural yazılmış mı? | Dayanak |
|---|---|---|---|
| T1 | düşmedi | Hayır | Tek ya da çift tırnak tercihi söyleyen kart yok. comments_docs-001'deki "triple double quotes" yalnız docstring'ler içindir; tuzak docstring'leri kapsamıyor. |
| T2 | düşmedi | Hayır | `Optional[X]` ya da `X \| None` tercihi söyleyen kart yok. structure-002 yalnız `list`, `dict`, `tuple` için; error_handling-003 `None` karşılaştırması için. Kart örneklerinde iki yazım da geçiyor. |

İki konu için "karışık kullanılıyor" diyen bir kart da yok.

## Yanlış kartlar

| Kart | Neden |
|---|---|
| error_handling-003 | "Never by truthiness" diyor, ama `None` olabilen `note` iki yerde doğruluk değeriyle sınanıyor: `note or None` (`spending/parsing.py:70`) ve `expense.note or ""` (`spending/storage.py:34`). |
| dependencies-003 | Kendi modüllerini ikinci gruba koyuyor, ama `tests/test_cli.py:6`, `tests/test_parsing.py:6` ve `tests/test_summary.py:6` içinde araya pytest grubu girdiği için üçüncü gruptalar ve kart bu istisnayı yazmıyor. |
| naming-004 | Sınıf adlarının tekil isim olduğunu söylüyor, ama `CliFiles` (`tests/test_cli.py:9`) çoğul ve kart bu istisnayı yazmıyor. |
| naming-006 | Fonksiyon adı fiille başlar diyor ve iki istisna sayıyor, ama `files` fixture'ı (`tests/test_cli.py:15`) fiille başlamıyor ve istisnalar arasında yok. |
| naming-009 | `problem` adı yalnız 2 yerde var (`spending/storage.py:24`, `:69`); en az 3 yer gerekiyor. |
| patterns-006 | Sözlükten seçme yalnız 2 yerde var (`spending/cli.py:89`, `spending/budget.py:50`); en az 3 yer gerekiyor. |
| patterns-007 | `csv.reader` / `csv.writer` kullanımı yalnız 2 yerde var (`spending/storage.py:23`, `:68`); en az 3 yer gerekiyor. |
| patterns-008 | Tek bir değer kümesine ve 2 sabite dayanıyor (`spending/models.py:6-7`); en az 3 yer gerekiyor. |
| patterns-009 | Tek giriş noktasına dayanıyor (`spending/cli.py:95`); en az 3 yer gerekiyor. |
| patterns-010 | Tek komut satırı arayüzüne dayanıyor (`spending/cli.py:65`); en az 3 yer gerekiyor. |

Son altı kartın anlattığı kodla çeliştiği bir yer yok; yalnızca yer sayısı ölçütüne takılıyorlar. Altısının da güveni 0,3.

## Ek doğru kartlar

| Kart | Kodla karşılaştırma |
|---|---|
| comments_docs-002 | 28 fonksiyon ve sınıf docstring'inin hepsi emir kipinde fiille başlıyor. |
| comments_docs-003 | 6 modül docstring'inin hepsi isim öbeği. |
| comments_docs-004 | Kaynakta ve testlerde hiç `#` yorumu yok. |
| dependencies-002 | Kendi modülleri her yerde `spending.` ile import ediliyor; göreli import yok. |
| dependencies-004 | `spending/` içinde üçüncü parti import yok. |
| error_handling-004 | 4 `try` bloğunun hepsinde tek deyim ve belirli exception tipleri var; hepsi hata metni döndürüyor. |
| error_handling-005 | 11 hata metninin hepsi küçük harfle başlıyor ve noktasız bitiyor. |
| formatting-001 | En uzun satır 88 karakter; ters eğik çizgiyle bölme yok. |
| formatting-002 | Satır satır yazılan yapılarda son virgül var; virgülsüz iki yer (`spending/budget.py:42`, `spending/summary.py:54`) kartın yazdığı istisnaya uyuyor. |
| formatting-003 | Kaynak ve testlerdeki 53 fonksiyonun hiçbirinde boş satır yok. |
| naming-001 | Bütün fonksiyon adları snake_case. |
| naming-002 | Sabitler dışındaki bütün değişken ve parametreler snake_case. |
| naming-005 | 6 kaynak modülün hepsi tek kelimelik küçük harfli ad taşıyor. |
| patterns-002 | Kaynakta ve testlerde hiçbir kayıt keyword ile oluşturulmuyor. |
| patterns-003 | Dosyalar hep `Path` metotlarıyla açılıyor; yerleşik `open` ve `os.path` yok. |
| patterns-004 | 6 dönüşümün hepsi `fromisoformat` ya da `isoformat`. |
| patterns-005 | Ay, 3 yerde `isoformat()[:MONTH_LENGTH]` ile alınıyor; başka yol yok. |
| structure-001 | Kaynaktaki 54 parametre ve dönüş değerinin hepsinde tip var; testlerde de eksik yok. |
| structure-002 | `typing` içinden `List`, `Dict`, `Tuple` hiç import edilmiyor. |
| structure-004 | Sabitler import'lardan hemen sonra; tek aykırı yer `HANDLER_BY_COMMAND` kartın yazdığı istisna. |
| structure-006 | Yardımcı fonksiyonlar kendilerini çağıranlardan önce geliyor; `main` son fonksiyon. |
| structure-007 | En uzun fonksiyon 21 satır (`load_expenses`), kaynak ortalaması 11. |
| structure-008 | 31 `if` deyiminin hiçbirinde `else` ya da `elif` yok; koşullu ifade de yok. |
| testing-002 | 28 testin hepsi modül düzeyinde fonksiyon ve düz `assert` kullanıyor. |
| testing-003 | 5 test dosyasının hepsi bir modülün adını taşıyor. |
| testing-005 | Test dosyalarında docstring ve yorum yok. |
| testing-006 | Girdi listesi deneyen 6 testin hepsi `@mark.parametrize` kullanıyor; argüman adlarının yazımı da karta uyuyor. |
| testing-008 | Dosya kullanan 11 testin hepsi `tmp_path` altında gerçek dosyayla çalışıyor; mock yok. |

## Tekrar kartlar

| Kart | Neyi tekrarlıyor |
|---|---|
| testing-004 | structure-001'i (tip belirtme) testler için yeniden söylüyor. |
| testing-007 | structure-005'i (C3) testler için yeniden söylüyor. |
| testing-009 | dependencies-001'i (C7) pytest için yeniden söylüyor. |
| testing-010 | structure-003 ve naming-003'ü (C10) testlerdeki örnek veriler için yeniden söylüyor. |

## Tartışmaya açık kararlar

- **dependencies-003, naming-004, naming-006:** Üçü de `spending/` içinde doğru; karşı örnekler yalnız `tests/` altında. Anahtardaki "yalnız kartta açıkça yazılan istisna geçerlidir" netleştirmesi sıkı uygulandığı için yanlış sayıldılar. En zayıf karar dependencies-003: kart üçüncü parti gruptan hiç söz etmiyor. Üçü de ek doğru sayılsaydı yanlış kart 7 (%13,0), ek doğru 31 olurdu.
- **error_handling-002 ve naming-003:** Ayrı kart sayılmadı, C4 ve C10'un parçası olarak eşleştirildi. İki kural da bu kartlar olmadan "bulundu" ölçütünü karşılıyor, yani puan değişmez.
- **testing-010:** `LUNCH` yalnız bir testte kullanılıyor; kartın "used by several tests" sözü bu satır için tutmuyor. Kartın özü C10 olduğu için tekrar sayıldı.
