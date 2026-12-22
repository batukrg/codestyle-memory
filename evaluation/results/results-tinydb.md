# tinydb kartlarının doğruluk ölçümü

- Kartlar: `C:\SchoolProjects\codestyle-memory\habits\tinydb` (63 kart, hepsi tam metin okundu)
- Kod: `C:\SchoolProjects\codestyle-demo\tinydb` (`tinydb/` 2395 satır ve `tests/` tamamen okundu)
- Sayılabilen iddialar Python `ast` ve `tokenize` ile yeniden sayıldı.
- Cevap anahtarı yok. Kararları tek bir değerlendirici verdi.

## Özet

| Toplam | Doğru | Yanlış | Ana fikri yanlış | Ayrıntısı yanlış | Tekrar |
|---:|---:|---:|---:|---:|---:|
| 63 | 54 (%85,7) | 9 (%14,3) | 1 | 8 | 0 |

## Sonucu etkileyen kapsam kararı

`testing` dışındaki kartlar yalnızca `tinydb/` paketine göre değerlendirildi, çünkü bu kartların bütün kanıt satırları ve toplamları paketten geliyor. Ancak bazı kartlar bu sınırı metinde yazmıyor. Kapsamını yazmayan kartlara testler de karşı örnek sayılırsa 9 kart daha yanlış olur ve sonuç **45 doğru / 18 yanlış (%71,4)** olur. Bu 9 kart aşağıda "Kapsamını yazmayan kartlar" bölümünde.

## Yanlış kartlar

### Ana fikri yanlış (1)

| Kart | Neden | Yer |
|---|---|---|
| dependencies-005 | "3 yol işlemi" tek bir fonksiyondaki tek bir `if` bloğu; bağımsız yer sayısı 1 olduğu için alışkanlık kanıtı yetersiz. | tinydb/storages.py:24-28 |

### Ana fikri doğru, ayrıntısı yanlış (8)

| Kart | Neden | Yer |
|---|---|---|
| comments_docs-004 | `noop` docstring'i fiille değil "Always evaluate" ile, yani zarfla başlıyor ve istisnalarda yok. | tinydb/queries.py:547 |
| comments_docs-009 | Kart yalnızca tek backtick'i istisna sayıyor; yaklaşık 27 kod adı ise hiç işaretlenmeden yazılmış (`_update_table`, `doc_id`, `__getattr__`). | tinydb/table.py:516, tinydb/table.py:380, tinydb/database.py:258, tinydb/middlewares.py:53 |
| comments_docs-011 | Satır sonundaki "any of the writing modes" yorumu küçük harfle başlıyor; kod adı veya `...` devamı değil ve kart bunu belirtmiyor. | tinydb/storages.py:116 |
| comments_docs-013 | "Always" deniyor, ama `FrozenDict` içindeki `clear`, `setdefault` ve `popitem` sınıf düzeyi atamalarında `#:` yok. | tinydb/utils.py:139-141 |
| naming-002 | Tek istisna olarak PascalCase sınıf takma adı verilmiş; tip takma adı `CB` ve TypeVar'lar (`K`, `V`) büyük harfli. | tinydb/mypy_plugin.py:9, tinydb/utils.py:9 |
| patterns-004 | `_coerce_doc_ids` bir listeyi comprehension yerine `for` ve `append` ile dönüştürüp filtreliyor. | tinydb/table.py:456-461 |
| structure-007 | "5 of 5" yanlış: `is_cacheable()` ve `tables()` parametresiz, hesaplanan değer döndürüyor ama property değil. | tinydb/queries.py:100, tinydb/database.py:135 |
| testing-004 | İki test beklenen `KeyError` hatasını `pytest.raises` yerine `try/except/pass` ile ele alıyor. | tests/test_utils.py:14, tests/test_utils.py:76 |

## Tekrar

Tam tekrar yok. En yakın çiftler farklı şeyler söylüyor:

- comments_docs-001 (tırnakların yeri) ile formatting-002 (tırnak türü)
- comments_docs-013 (`#:` belgeleme) ile naming-006 (küçük harfli ad)
- dependencies-002 (soyut tiplerin kaynağı) ile dependencies-003 (import biçimi)
- formatting-005 (çağrı) ile formatting-006 (imza)

## Bütün kartların kararı

| Kart | Karar | Yeniden sayım / not |
|---|---|---|
| comments_docs-001 | doğru | 91 docstring, 2 istisna, ikisi de yazılı |
| comments_docs-002 | doğru | 24 modül ve sınıf, 3 eksik |
| comments_docs-003 | doğru | Override dışı 7 eksik, hepsi yazılı |
| comments_docs-004 | yanlış (ayrıntı) | 70 fonksiyon docstring'i, 3 istisna (kart 2 diyor) |
| comments_docs-005 | doğru | 91'de 5 istisna |
| comments_docs-006 | doğru | 47 `:param`, 1 `:type` |
| comments_docs-007 | doğru | 11 `:returns:`, 4 `:return:` |
| comments_docs-008 | doğru | 19 docstring'de `>>>` |
| comments_docs-009 | yanlış (ayrıntı) | 118 çift, 12 tek, yaklaşık 27 işaretsiz |
| comments_docs-010 | doğru | Satır sonunda 1 açıklama yorumu |
| comments_docs-011 | yanlış (ayrıntı) | Yazılı 5 istisna dışında 1 yorum daha |
| comments_docs-012 | doğru | Noktalı 4 yorum, hepsi yazılı; toplam 97 (kart 96) |
| comments_docs-013 | yanlış (ayrıntı) | 8 ayar uyuyor, 3 genel atama uymuyor |
| comments_docs-014 | doğru | Pakette 13 satır, URL yok |
| dependencies-001 | doğru | 12 göreli, 1 mutlak |
| dependencies-002 | doğru | 6 modül; utils.py `abc.MutableMapping` yazıyor ama kaynak yine `collections.abc` |
| dependencies-003 | doğru | 20 import, takma ad yok |
| dependencies-004 | doğru | 5 modül |
| dependencies-005 | yanlış (ana fikir) | 3 satır, tek blok |
| error_handling-001 | doğru | 22 `raise`, özel sınıf yok |
| error_handling-002 | doğru | 19 mesaj, 1 istisna |
| error_handling-003 | doğru | 7 `try`, 6'sında tek üst düzey deyim (biri `for` döngüsü) |
| error_handling-004 | doğru | 7 `except`, 5'i yedek değere dönüyor |
| formatting-001 | doğru | Çift tırnak yalnızca yazılı 2 yerde |
| formatting-002 | doğru | 91 / 91 |
| formatting-003 | doğru | 2395 satırda 19 uzun satır |
| formatting-004 | doğru | Yazılı 4 istisna; uyan çağrı 21 (kart 18) |
| formatting-005 | doğru | Sondaki virgül 0; çağrı sayısı 21 (kart 18) |
| formatting-006 | doğru | 14 imza, 4 virgüllü |
| formatting-007 | doğru | 53'te 4 istisna; docstring'den hemen sonraki return'ler sayılmadı |
| formatting-008 | doğru | 13'te 1 istisna |
| naming-001 | doğru | Karşı örnek yok |
| naming-002 | yanlış (ayrıntı) | `CB` ve TypeVar'lar yazılmamış |
| naming-003 | doğru | 14 / 14 |
| naming-004 | doğru | 9'da 1 istisna |
| naming-005 | doğru | 5 / 5 |
| naming-006 | doğru | 8'de 1 istisna |
| naming-007 | doğru | 15 alt çizgili, 8 alt çizgisiz |
| patterns-001 | doğru | 8 `format()`, 7 f-string, `%` yok |
| patterns-002 | doğru | 30 / 30 |
| patterns-003 | doğru | 20 `isinstance` |
| patterns-004 | yanlış (ayrıntı) | 19 comprehension, `map`/`filter` yok, 1 dönüştürme döngüsü |
| patterns-005 | doğru | Tam sınırda: 2 üyelik testi, 1 döngü |
| patterns-006 | doğru | 7 / 7 |
| patterns-007 | doğru | 6 / 6 |
| patterns-008 | doğru | 10 çağrı; `table.py` içinde tek `storage.write` |
| structure-001 | doğru | 123 parametre, 15 tipsiz |
| structure-002 | doğru | 82 fonksiyon, 18 tipsiz |
| structure-003 | doğru | 26 / 26 |
| structure-004 | doğru | 40 / 40 |
| structure-005 | doğru | 43 / 43 |
| structure-006 | doğru | 5 / 5 |
| structure-007 | yanlış (ayrıntı) | 5 property, en az 2 karşı örnek |
| structure-008 | doğru | 14 / 14 |
| testing-001 | doğru | 179 test, test sınıfı yok |
| testing-002 | doğru | 9 modülün 7'si |
| testing-003 | doğru | 77 test `db` kullanıyor; kartın listesinde olmayan 2 test (tests/test_middlewares.py:23, tests/test_tinydb.py:471) yazılı "boş yeni veritabanı" istisnasına giriyor |
| testing-004 | yanlış (ayrıntı) | 33 `raises`, 6'sı `match` ile; ayrıca 2 `try/except` |
| testing-005 | doğru | 21 test `tmpdir` kullanıyor, 4 istisna yazılı |
| testing-006 | doğru | 179'da 12 docstring |
| testing-007 | doğru | 113 test çok assert'li, 1 `parametrize` |
| testing-008 | doğru | 13 yerel sınıf, mock yok |
| testing-009 | doğru | 221 sağda, 4 solda; kart yalnızca literal'leri kapsıyor |

## Kapsamını yazmayan kartlar

Bu kartlar pakette doğru, ancak "yalnızca paket" demiyor ve testlerde bozuluyor. Ana tabloda doğru sayıldılar.

| Kart | Testlerdeki karşı örnek |
|---|---|
| comments_docs-002 | tests/test_queries.py:1 (modül docstring'i yok) |
| comments_docs-003 | tests/test_tinydb.py:12 (179 testin 167'sinde yok; testing-006 bunu ayrıca söylüyor) |
| comments_docs-005 | tests/test_storages.py:54 |
| comments_docs-006 | tests/test_storages.py:216 |
| comments_docs-012 | tests/test_tinydb.py:464 |
| formatting-001 | tests/test_utils.py:8 (testlerde 78 çift tırnaklı metin parçası) |
| formatting-004 | tests/test_tinydb.py:73 |
| structure-001 | tests/test_tables.py:8 |
| structure-002 | tests/test_tinydb.py:12 |

## Hiçbir karta girmeyen alışkanlıklar

1. **Sorgu işlemleri tek kalıpla yazılıyor.** Her işlem `_generate_test(test, ('işlem', self._path, ...))` döndürüyor, böylece test ile önbellek hash'i birlikte tanımlanıyor. 14 çağrı: tinydb/queries.py:292, 368, 433, 522.
2. **Kod adım adım yorumlanıyor.** Neredeyse her küçük adımın üstünde ne yaptığını veya nedenini anlatan bir yorum var; pakette 339 yorum satırı bulunuyor. Kartlar yorumun yerini ve biçimini anlatıyor, bu yoğunluğu anlatmıyor. Örnek: tinydb/storages.py:143-161, tinydb/table.py:886-903.
3. **Sorgu testleri hash'i de doğruluyor.** `assert hash(query)` türü kontrol 50 kez geçiyor: tests/test_queries.py:20, 59, 85.
4. **Özelleştirme noktaları sürümle işaretleniyor.** `.. versionadded:: 4.0` 9 yerde var: tinydb/table.py:77, tinydb/database.py:74.
5. **Docstring'lerde Sphinx çapraz başvurusu kullanılıyor.** `:class:`, `:meth:` ve `:attr:` 13 kez geçiyor: tinydb/queries.py:77, tinydb/database.py:237.
6. **Depolama testleri "Write contents" / "Verify contents" yorumlarıyla bölünüyor.** 18 yorum: tests/test_middlewares.py:16, tests/test_storages.py:21.
7. **Tip denetleyicisi için `cast()` kullanılıyor.** 5 yer: tinydb/table.py:528, 605, 716, tinydb/utils.py:91, 102.

## Sınırlar

- Yanlışların çoğu tek bir karşı örneğe dayanıyor; ölçüt "belirtilmemiş bir karşı örnek yeter" dediği için sayıldılar.
- Kararsız kalınıp kurala göre yanlış sayılanlar: comments_docs-004, comments_docs-013, naming-002, dependencies-005.
- "İşaretsiz kod adı" sayısı düzenli ifadeyle bulundu, bu yüzden yaklaşıktır.
- Kartlar ve kaynak kod değiştirilmedi, klasördeki diğer sonuç dosyaları açılmadı.
