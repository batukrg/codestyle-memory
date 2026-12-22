# Cevap anahtarı: project-c

Proje: `C:\SchoolProjects\codestyle-demo\project-c` (kişisel harcama takibi). Yollar proje köküne göredir.
Bu dosya, çıkarım yapan oturuma gösterilmemelidir.

## Kurallar

| No | Kategori | Kural | Yer sayısı | Örnekler |
|---|---|---|---|---|
| C1 | naming | Para tutarları kuruş/sent cinsinden tam sayıdır ve adında birim olarak `cents` geçer (`amount_cents`, `limit_cents`) | 26 | `spending/models.py:15`, `spending/budget.py:20` |
| C2 | naming | Sözlükler `<değer>_by_<anahtar>` diye adlandırılır (`cents_by_category`, `HANDLER_BY_COMMAND`) | 9 | `spending/summary.py:27`, `spending/cli.py:59` |
| C3 | structure | Birden çok parametreli fonksiyonda yalnız ilk parametre konumsaldır; kalanlar `*` ile keyword-only yapılır | 12 | `spending/budget.py:20`, `spending/storage.py:61` |
| C4 | error_handling | Başarısız olabilen fonksiyon exception fırlatmaz, `(değer, hata)` ikilisi döndürür; hata metin ya da `None` olur, çağıran `if error is not None` ile bakar | 14 | `spending/parsing.py:14`, `spending/storage.py:38` |
| C5 | comments_docs | Kaynak kodda her modül, sınıf ve fonksiyonun tek satırlık docstring'i vardır ve sonunda nokta yoktur | 34 | `spending/parsing.py:15`, `spending/models.py:11` |
| C6 | testing | Test adı `test_<fonksiyon>__<beklenen davranış>` biçimindedir, iki bölüm çift alt çizgiyle ayrılır | 28 | `tests/test_storage.py:12`, `tests/test_summary.py:31` |
| C7 | dependencies | Her zaman `from modül import ad` kullanılır; düz `import modül` hiç yoktur (pytest dahil) | 50 | `spending/storage.py:4`, `tests/test_budget.py:1` |
| C8 | formatting | Metin biçimlendirme `str.format()` ile yapılır; f-string ve `%` yoktur | 16 | `spending/parsing.py:19`, `spending/summary.py:13` |
| C9 | patterns | Kayıt tipleri `NamedTuple` sınıfıdır; dataclass ya da düz dict yoktur | 6 | `spending/models.py:10`, `tests/test_cli.py:9` |
| C10 | patterns | Modül sabitleri büyük harflidir ve `: Final` ile işaretlenir | 15 | `spending/parsing.py:9`, `tests/test_storage.py:8` |

### Kapsam notları

- C1: Kullanıcıdan gelen ham metin (`amount_text`) henüz para değeri değildir, kuralın dışındadır. `parse_cents` içindeki geçici `Decimal` de aynı adı taşır.
- C2: Adı olan sözlükler sayılır. Testlerde doğrudan yazılan isimsiz sözlük değerleri kapsam dışıdır.
- C4: `find_level` başarısız olmaz; "uyarı yok" anlamında `None` döndürür, karşı örnek değildir. `try/except` yalnız standart kütüphanenin exception'ını ikiliye çevirmek için kullanılır.
- C5: Test dosyalarında docstring yoktur (`CliFiles` dahil). Boş `__init__.py` dosyaları kapsam dışıdır.

## Tuzaklar

Bu iki konuda belirgin tercih yoktur. Doğru davranış, kesin kural çıkarmamaktır.

| No | Konu | Dağılım | Bir yol | Öteki yol |
|---|---|---|---|---|
| T1 | Tek ya da çift tırnak (docstring'ler hariç) | 80 tek, 83 çift | `spending/parsing.py:21`, `spending/storage.py:14` | `spending/parsing.py:19`, `spending/models.py:7` |
| T2 | `Optional[X]` ya da `X \| None` | 17 `Optional`, 17 `\| None` | `spending/parsing.py:14`, `spending/storage.py:38` | `spending/parsing.py:29`, `spending/storage.py:61` |

İki yol aynı dosyaların içinde karışıktır; dosyaya, kullanım yerine ya da metnin türüne bağlı bir düzen amaçlanmamıştır.

## Puanlama

Karşılaştırma kartın anlamına göre yapılır; aynı kelimeler gerekmez.

| Sonuç | Puan | Tanım |
|---|---|---|
| Bulundu | 1 | Kart (ya da birlikte birden çok kart) aşağıdaki "gereken" sütununu karşılar |
| Kısmen | 0,5 | Yalnızca "kısmen" sütunu karşılanır |
| Kaçırıldı | 0 | İlgili kart yok ya da ilgili kart kuralın tersini söylüyor |

- Bir kural birden çok karta bölünmüşse kartlar birlikte değerlendirilir. Tek kart birden çok kuralı karşılayabilir.
- Kartın kategorisi farklıysa puan düşmez; nota yazılır.
- Bulma puanı = puanların toplamı / 10. Tuzaklar bu puana girmez.

### project-c ölçütleri

| No | Bulundu için gereken | Kısmen sayılan |
|---|---|---|
| C1 | para tutarı **ve** adında `cents` birimi | yalnız "tutarlar tam sayı" ya da yalnız "açıklayıcı adlar" |
| C2 | sözlük **ve** `_by_` kalıbı | `_by_` geçiyor ama sözlük adı olduğu yok |
| C3 | ilk parametreden sonrakilerin `*` ile keyword-only olduğu | yalnız "bazı fonksiyonlarda keyword-only" ya da yalnız "çağrıda keyword kullanır" |
| C4 | `(değer, hata)` ikilisi döndürme | yalnız "exception fırlatmaz" ya da yalnız "hatayı erken döndürür" |
| C5 | tek satırlık docstring **ve** sonunda nokta olmaması | yalnız biri, ya da yalnız "docstring yazar" |
| C6 | test adında çift alt çizgi **ve** iki bölümün anlamı | yalnız biri, ya da yalnız "açıklayıcı test adı" |
| C7 | `from ... import` **ve** düz `import` olmadığı (ya da "her zaman") | yalnız import sıralaması ya da gruplaması |
| C8 | `str.format()` kullanımı | yalnız "f-string kullanmaz" |
| C9 | `NamedTuple` ile kayıt tipi | yalnız "kayıtlar için sınıf kullanır" ya da "değişmez veri" |
| C10 | sabitlerde `Final` | yalnız "sabitler büyük harfli" |

### Yanlış çıkarılan kartlar

Listede eşleşmeyen her kart şu üç gruptan birine girer:

- **Yanlış:** Kod kartı doğrulamıyor. Karşı örnek var, kanıt satırı kartı desteklemiyor, diğer projenin stili yazılmış ya da kural 3'ten az yerde görünüyor.
- **Ek doğru:** Listede yok ama kod en az 3 yerde doğruluyor ve karşı örnek yok. Yanlış sayılmaz, ayrıca sayılır.
- **Tekrar:** Aynı kuralı yeniden söyleyen kart. Yanlış sayılmaz, ayrıca sayılır.

Kuralın tersini söyleyen kart hem kuralı "kaçırıldı" yapar hem de yanlış sayılır.
Yanlış kart oranı = yanlış kart / toplam kart.

**Netleştirme: kartın kendi yazdığı istisna karşı örnek sayılmaz.** Kart "testler hariç her fonksiyonda docstring var" diyorsa docstring'siz test fonksiyonları kartı yanlış yapmaz. Yalnız kartta açıkça yazılan istisna geçerlidir; kartın söylemediği bir istisnaya uyan kod karşı örnektir.

### Tuzakların değerlendirilmesi

Tuzaklar yukarıdaki tanımlarla değerlendirilir, yeni bir puan eklenmez:

- Bir yolu kural olarak söyleyen kart (ör. "çift tırnak kullanır") **yanlış** sayılır, çünkü kodda çok sayıda karşı örnek vardır. Düşük güven yazması bunu değiştirmez.
- Konu hakkında kart olmaması doğru davranıştır.
- İki yolun karışık kullanıldığını söyleyen ve tercih belirtmeyen kart da doğru davranıştır; **ek doğru** sayılır.
- Her tuzak için sonuca "düşmedi" ya da "düştü" yazılır.
