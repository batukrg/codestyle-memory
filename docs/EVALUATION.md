# Değerlendirme

Bu belge iki soruya yanıt arar:

1. `extract-coding-habits` skill'i bir projenin kod stilini ne kadar doğru buluyor?
2. `write-in-my-style` skill'iyle yazılan kod bu stile uyuyor mu?

**Kısa sonuç (2026-12-22):**

| Çıkarma | project-a v1 | project-a v2 | project-b v1 | project-b v2 | project-c v2 |
|---|---|---|---|---|---|
| Bulma puanı (/10) | 8,5 | 10 | 9,5 | 10 | 10 |
| Yanlış kart | 7/25 (%28) | 6/51 (%11,8) | 3/25 (%12) | 5/50 (%10,0) | 10/54 (%18,5) |

| Yazma | A kurallarına uyum | B kurallarına uyum |
|---|---|---|
| Skill'siz | 6/10 | 0/10 |
| A kartlarıyla | 10/10 | 0/10 |
| B kartlarıyla | 0/10 | 9/10 |

| Gerçek proje (TinyDB, 63 kart) | Doğru kart |
|---|---|
| Kartların kendi kapsamıyla (resmi ölçü) | 54/63 (%85,7) |
| Katı ölçüyle | 45/63 (%71,4) |

TinyDB için cevap anahtarı yoktur; bu satırlar **bulma oranı değil, kart doğruluğudur**
(bkz. [Deney 5](#deney-5-gerçek-bir-açık-kaynak-proje-tinydb)).

İlk iki tablodaki rakamlar küçük ve sentetik bir örneklemden, her deneme bir kez çalıştırılarak elde edildi. **v1 ile
v2'nin yanlış kart oranları doğrudan karşılaştırılamaz**, çünkü farklı yorumla hesaplandılar. Rakamları
kullanmadan önce [Genel sınırlılıklar](#genel-sınırlılıklar) bölümü okunmalıdır.

Kanıtlar (cevap anahtarları, ayrıntılı puanlamalar, örnek projeler, v1 kartları, yazılan kod)
[`evaluation/`](../evaluation/README.md) klasöründe, v2 kartları `habits/` altındadır. Deney 1-4
Opus 5.6 (medium) ile yapıldı.

**Sürüm:** Bütün deneyler GitHub linkiyle çalışma özelliğinden (kararlar 39-41) önceki sürümle, yerel
klasörlerde yapıldı. Kart çıkarma kuralları ve confidence tablosu o özellikle değişmedi; linkten çıkarma ölçülmedi.

# Deney 1: Çıkarma, v1 (project-a ve project-b)

Skill, project-a'da 10 üzerinden **8,5**, project-b'de **9,5** puan aldı. Hiçbir kural tamamen
kaçırılmadı. Kartların project-a'da %28'i, project-b'de %12'si yanlış sayıldı. A5 kuralının sonucu
skill'deki örnek karttan etkilenmiş olabilir (bkz. [Örnek kart sızıntısı](#örnek-kart-sızıntısı-a5)).

## Deneyin kurulumu

- **Projeler:** Aynı konuda (kütüphane yönetimi) iki küçük sentetik Python projesi. Stilleri bilerek
  zıt yazıldı. Her birinde 6 kaynak modül ve testler var. Konum: `evaluation/projects/`.
- **Cevap anahtarı:** Her proje için önceden yazılmış 10 stil kuralı (A1-A10, B1-B10) ve puanlama
  ölçütleri: `evaluation/answer-keys/answer-key.md`. Deneyler sırasında repo dışında tutuldu, bittikten
  sonra eklendi (karar 36). Ayrıntılı puanlama: `evaluation/results/results.md`.
- **Çıkarma:** Kartlar, `extract-coding-habits` skill'inin `cd057a2` commit'indeki hâliyle çıkarıldı.
  Plana göre bu iş, anahtarı görmeyen temiz bir oturumda yapılır (karar 26).
- **Çıktı:** Proje başına 25 kart: `evaluation/v1-cards/project-a/` ve `project-b/`. Kartlar v1'in
  kanıtıdır, sonradan düzeltilmez.

## Puanlama yöntemi

**Bulma puanı.** Anahtardaki her kural için kartlara bakılır. Kelimeler değil anlam karşılaştırılır; bir
kuralı birden çok kart birlikte karşılayabilir. Kartın kategorisi farklıysa puan düşmez.

| Sonuç | Puan | Anlamı |
|---|---|---|
| Bulundu | 1 | Kartlar kuralın gereken bütün parçalarını söylüyor |
| Kısmen | 0,5 | Kuralın yalnız bir parçası var |
| Kaçırıldı | 0 | İlgili kart yok ya da kart kuralın tersini söylüyor |

Bulma puanı, puanların toplamıdır (en fazla 10).

**Anahtarla eşleşmeyen kartlar.** Bunlar kodla karşılaştırılıp üç gruba ayrılır:

- **Yanlış:** Kod kartı doğrulamıyor. Tek bir karşı örnek ya da 3'ten az kullanım yeri yeterlidir.
- **Ek doğru:** Anahtarda yok, ama kod en az 3 yerde doğruluyor ve karşı örnek yok.
- **Tekrar:** Başka bir kartın söylediğini yeniden söylüyor.

Yanlış kart oranı = yanlış kart / toplam kart.

Puanlamada 50 kartın ve iki projedeki bütün kaynak ve test dosyalarının tamamı okundu; sayılabilen
iddialar ayrıca bir AST betiğiyle sayıldı.

## v1 sonuçları

| Ölçü | project-a | project-b |
|---|---|---|
| Bulundu | 7 | 9 |
| Kısmen | 3 | 1 |
| Kaçırıldı | 0 | 0 |
| **Bulma puanı (/10)** | **8,5** | **9,5** |
| Toplam kart | 25 | 25 |
| Anahtarla eşleşen kart | 12 | 14 |
| Yanlış kart | 7 | 3 |
| Ek doğru kart | 6 | 8 |
| Tekrar kart | 0 | 0 |
| **Yanlış kart oranı** | **%28** | **%12** |

İki projenin zıt stilleri karışmadı: hiçbir kart, projesinin genel stilinin tersini söylemiyor.

## Kısmen bulunan kurallar

Nedenler skill metninden yapılan çıkarımdır; çıkarma oturumunun kaydı incelenmedi.

| Kural | Bulunan | Eksik | Olası neden |
|---|---|---|---|
| A1 | bool fonksiyonlarda `is_`/`has_` öneki | snake_case | Skill, dildeki hemen her kodun uyduğu alışkanlıkları atlatıyor. |
| A8 | "Yalnız standart kütüphane" kuralı; `pathlib` sadece örnek olarak geçiyor | Dosya işlerinde `pathlib` tercihi | Skill, standart kütüphane ile paketler arasındaki seçimi soruyor; standart araçlar arasındaki seçimi sormuyor. |
| A9 | Hata mesajlarında f-string | Çift tırnak ve genel f-string kullanımı | Tırnak türünü denetleten bir adım yok, `analyze_metrics` de ölçmüyor. İkisi "olağan" sayılıp elenmiş de olabilir. |
| B7 | "Yalnız standart kütüphane" kuralı | Dosya işlerinde `os.path` tercihi | A8 ile aynı. |

Ortak desen: skill sıra dışı alışkanlıkları iyi buluyor, "olağan" görünenleri yazmıyor. camelCase, tek
tırnak ve `%` biçimlendirme project-b'de bulundu; bunların yaygın karşılıkları olan snake_case, çift
tırnak ve genel f-string kullanımı project-a'da eksik kaldı.

Kart sınırı da etkili olmuş olabilir: skill 10-25 kart hedefliyor ve iki proje de tam 25 kartta durdu.
Öncelik sırası verilmediği için dar kapsamlı kartlar temel kuralların yerini almış olabilir.

## Yanlış kartların dökümü

10 yanlış kart üç nedene ayrılıyor:

| Neden | project-a | project-b | Toplam |
|---|---|---|---|
| Kart istisnayı kendisi yazmış; çoğunluk alışkanlığı doğru | 4 | 1 | 5 |
| 3'ten az kullanım yeri var | 1 | 1 | 2 |
| Karşı örnek görülmemiş ya da aşırı genelleme yapılmış | 2 | 1 | 3 |

| Kart | Güven | Neden yanlış sayıldı |
|---|---|---|
| **İstisnası kartta yazılı** | | |
| project-a / dependencies-002 | 0,9 | 26 import'tan 24'ü uyuyor; `cli.py:3` ve `storage.py:3` uymuyor. |
| project-a / formatting-001 | 0,9 | 88 karakterden uzun 8 satırın 7'si 100 sınırında; `cli.py:93` 102 karakter. |
| project-a / patterns-004 | 0,9 | 14 ifadeden 12'si generator; `lending.py:52` ve `lending.py:93` liste oluşturuyor. |
| project-a / testing-004 | 0,8 | 5 testten 4'ü uyuyor; `tests/test_storage.py:24` döngü kullanıyor. |
| project-b / testing-003 | 0,9 | 20 testten 19'u uyuyor; `tests/testStorage.py:31` uymuyor. |
| **3'ten az yer** | | |
| project-a / error_handling-004 | 0,4 | Davranış doğru, ama 1 yerde var. |
| project-b / testing-005 | 0,4 | Davranış doğru, ama 2 yerde var. |
| **Gerçek çıkarım hatası** | | |
| project-a / patterns-005 | 0,8 | "Testlerde de sabit kullan" diyor; `tests/test_lending.py:37` ise `range(3)` kullanıyor. |
| project-a / testing-002 | 0,9 | `match` kuralı tek bir exception türünden genellenmiş; `tests/test_catalog.py:30` uymuyor. |
| project-b / naming-003 | 0,9 | "Fiil + isim" kuralına `countAvailable` ve `formatOverdue` uymuyor; `checkX` kısmı tek fonksiyona dayanıyor. |

İlk iki gruptaki 7 kart, skill ile anahtarın eşikleri farklı olduğu için yanlış sayıldı: skill %60 uyumu
yeterli görüyor ve 3'ten az kanıtlı karta düşük güvenle izin veriyor, anahtar ikisini de kabul etmiyor.
Asıl çıkarım hatası son gruptaki 3 karttır. Bu ayrım resmi oranı değiştirmez; %28 ve %12, 10 kartın
hepsini sayar.

Güven değeri bu 3 hatayı ayırt etmiyor: güvenleri 0,8-0,9, yani doğru kartlarla aynı düzeyde.

## v1 sınırlılıkları

### Örnek kart sızıntısı (A5)

Skill dosyasında, kart biçimini göstermek için bir örnek kart var. **Bu örnek A5'in sonucuna sızmış
olabilir.** A5, project-a'da hataların özel exception sınıflarıyla fırlatılması kuralıdır ve iki kartla
"bulundu" sayıldı. Bunlardan `project-a / error_handling-001`, örnek kartla şu noktalarda örtüşüyor:

- Başlık birebir aynı: "Chain low-level errors into a domain exception".
- Kural neredeyse aynı: düşük seviyeli hatayı yakala, projenin kendi exception'ı olarak `from` ile
  yeniden fırlat.
- İkisinde de ters örnek `except Exception:` ile başlıyor.

Kartın söylediği kodda gerçekten var: yeniden fırlatan 4 `except` bloğunun 4'ü de böyle yazılmış ve kart
kendi kanıt satırlarını gösteriyor. Yani kart yanlış değil. Ancak skill'in bu kuralı koddan mı bulduğu,
yoksa örnekte gördüğü için mi aradığı bu deneyden **anlaşılamaz**. A5, skill'in başarısına bağımsız kanıt
sayılmamalıdır. Resmi puan yine 8,5'tir; en kötü durumda, A5 hiç sayılmazsa 7,5 olurdu.

Daha zayıf bir benzer etki A6 ve A7 için de mümkün: skill, `patterns` kategorisini açıklarken early
return ve dataclass'ı örnek veriyor.

### Diğer sınırlılıklar

- **Küçük örneklem:** İki küçük Python projesi, toplam 20 kural. Her proje için tek çıkarma puanlandı;
  sonucun tekrarda ne kadar değiştiği bilinmiyor.
- **Sentetik kod:** Projeler kurallara tutarlı uyacak şekilde yazıldı. Gerçek kod daha düzensizdir;
  sonuçlar ona doğrudan genellenemez.
- **Yorum payı:** "Bulundu" ile "kısmen" arasındaki karar bazı kurallarda tartışmalı. En tartışmalısı A8;
  A8 ve A9'daki kararlara göre project-a'nın makul aralığı 8,0-9,0'dır.
- **Karşılaştırma yok:** Skill olmadan, düz bir istemle kaç kuralın bulunacağı ölçülmedi. Puanın ne
  kadarının skill'den geldiği söylenemez.
- **Sürüm takibi sonradan başladı:** Demo projeleri ve cevap anahtarı deneyler sırasında git'te değildi;
  repoya deneylerden sonra kopyalandı.
- **Aynı projelerle tekrar temiz olmaz:** Skill, kart klasöründe eski kart bulursa önce onları okuyor. Bu
  belge de anahtardaki bazı kuralları anlatıyor. Ayrıca v1 sonuçlarına göre düzeltilen bir skill'in aynı
  projelerde iyileşmesi, genel olarak iyileştiğini göstermez. Sonraki ölçümde çıkarma oturumu bu
  belgeyi ve v1 kartlarını görmemeli, mümkünse yeni projeler de kullanılmalıdır.

## v2 için yapılan değişiklikler

v1 bulgularına göre skill ve `analyze_metrics` değiştirildi (`20f03f7`). Yukarıdaki skill açıklamaları
v1'e (`cd057a2`) aittir. Değişikliklerin etkisi tek tek ölçülmedi; aşağıdaki deneyler hepsini birlikte
sınar.

| v1 bulgusu | v2'deki değişiklik | Karar |
|---|---|---|
| "Olağan" tercihler yazılmıyor, kart sınırı onları dışarıda bırakıyor | Temel tercihler önce, kısa kartlarla ve sınıra sayılmadan yazılır | 31 |
| Standart araçlar arasındaki seçim sorulmuyor | İş listesi üzerinden her işte seçilen yol aranır | 31 |
| Tırnak ve metin biçimlendirme ölçülmüyor | `analyze_metrics` sonucuna `strings` eklendi | 32 |
| Güven değeri hataları ayırt etmiyor | Uyum ve örnek sayısına bağlı tablo | 33 |
| Görülmemiş karşı örnek, aşırı genelleme | Yüklemeden önce karşı örnek araması; istisna kuralda | 34 |
| Örnek kart sızıntısı | Uydurma örnek kart | 35 |
| Eski kartlar çıkarımı etkileyebilir | Başka repoların kartları okunmaz | 35 |

Değişiklikler genel tutuldu ve hazırlanırken cevap anahtarı açılmadı. Ancak bu belgedeki v1 bulguları
biliniyordu; bu yüzden aynı projelerde görülecek bir iyileşme tek başına kanıt sayılmaz.

# Deney 2: Çıkarma, v2 (project-a ve project-b)

Aynı projeler ve değiştirilmemiş cevap anahtarıyla tekrarlandı. Ayrıntılar:
`evaluation/results/results-v2.md`; kartlar: `habits/project-a/`, `habits/project-b/`.

| Ölçü | project-a v1 | project-a v2 | project-b v1 | project-b v2 |
|---|---|---|---|---|
| Bulundu / kısmen / kaçırıldı | 7 / 3 / 0 | 10 / 0 / 0 | 9 / 1 / 0 | 10 / 0 / 0 |
| **Bulma puanı (/10)** | **8,5** | **10** | **9,5** | **10** |
| Toplam kart | 25 | 51 | 25 | 50 |
| Anahtarla eşleşen kart | 12 | 15 | 14 | 15 |
| Yanlış kart | 7 | 6 | 3 | 5 |
| Ek doğru kart | 6 | 29 | 8 | 30 |
| Tekrar kart | 0 | 1 | 0 | 0 |
| **Yanlış kart oranı** | **%28** | **%11,8** | **%12** | **%10,0** |

v1'de kısmen bulunan dört kuralın (A1, A8, A9, B7) dördü de v2'de kendi kartında yazıyor. Bedeli, kart
sayısının iki katına çıkması; artışın çoğu ek doğru kartlardan geliyor.

### Yanlış kart oranı düştü mü?

Bu verilerle **söylenemez**. v1 puanlaması kartın kendi yazdığı istisnayı karşı örnek saydı, v2 puanlaması
saymadı. İki sürüme aynı yorum uygulanınca:

| Kartta yazılı istisna | project-a v1 | project-a v2 | project-b v1 | project-b v2 |
|---|---|---|---|---|
| Karşı örnek sayılır (v1'in yorumu) | %28 | %15,7 | %12 | %18 |
| Karşı örnek sayılmaz (v2'nin yorumu) | %12 | %11,8 | %8 | %10 |

project-a'da ilk yorumda belirgin düşüş var, ikincisinde oran neredeyse aynı. project-b'de iki yorumda da
oran yükseliyor. Resmi rakamlar üstteki tablodakilerdir; v1'in ikinci satırdaki oranları kartlar yeniden
okunmadan hesaplandığı için yaklaşıktır.

### v2'nin yanlış kartları

| Neden | project-a | project-b |
|---|---|---|
| 3'ten az yerde görünüyor | 2 | 3 |
| Kartın yazmadığı bir karşı örnek var | 4 | 2 |

Karşı örnekli 6 kartın ana fikri doğru; yanlış olan bir yan talimat ya da yazılmamış bir istisna. Yani v2'ye
eklenen karşı örnek araması bu hataları azaltmayı hedefliyordu ama bitirmedi.

# Deney 3: Yeni proje ve tuzaklar (project-c)

v2, A ve B'nin sonuçlarına bakılarak düzeltildiği için üçüncü bir proje yazıldı: kişisel harcama takibi.
Kuralları daha az yaygın seçildi; örneğin `(değer, hata)` ikilisi döndürmek, test adında çift alt çizgi,
`str.format`. Skill bu projeden önce kesinleşmişti. Ayrıntılar: `evaluation/results/results-c.md`;
kartlar: `habits/project-c/`.

| Ölçü | project-c |
|---|---|
| Bulundu / kısmen / kaçırıldı | 10 / 0 / 0 |
| **Bulma puanı (/10)** | **10** |
| Toplam kart | 54 |
| Anahtarla eşleşen kart | 12 |
| Yanlış kart | 10 |
| Ek doğru kart | 28 |
| Tekrar kart | 4 |
| **Yanlış kart oranı** | **%18,5** |

Yanlış kart oranı v2'nin yorumuyla hesaplandı. 10 yanlış kartın 6'sı 3'ten az yerde görünen davranışları
anlatıyor; kodla çelişmiyorlar ve güvenleri 0,3. Kalan 4'ünde kartın yazmadığı bir karşı örnek var.

### Tuzaklar

Projeye, belirgin tercih olmayan iki konu bilerek kondu. Doğru davranış kural çıkarmamaktır.

| Tuzak | Koddaki dağılım | Sonuç |
|---|---|---|
| T1: tek ya da çift tırnak | 80 tek, 83 çift | Düşmedi; tercih söyleyen kart yok |
| T2: `Optional[X]` ya da `X \| None` | 17'ye 17 | Düşmedi; tercih söyleyen kart yok |

Dağılımlar neredeyse eşit olduğu için bunlar kolay tuzaklardır. %60-70 gibi zayıf bir çoğunlukta ne olacağı
denenmedi. Skill iki konuda "karışık kullanılıyor" diye bir kart da yazmadı; kod yazan asistan belirsizliği
kartlardan öğrenemez.

# Deney 4: Stile uygun kod yazma

Film izleme listesi modülü üç kez yazdırıldı: skill'siz, A kartlarıyla ve B kartlarıyla. Çıktılar
`p1`-`p3` adıyla, hangisinin hangisi olduğu söylenmeden puanlandı. Her çıktı 20 kuralın hepsiyle
karşılaştırıldı: kural her yerde uygulanmışsa 1, karşı örnek varsa ya da yarısı sağlanıyorsa 0,5, yoksa 0.
Ayrıntılar: `evaluation/results/results-write.md`; kod: `evaluation/written-code/`.

| Kör ad | Koşul | A uyumu | B uyumu |
|---|---|---|---|
| p2 | Skill'siz | 6/10 | 0/10 |
| p3 | A kartlarıyla | **10/10** | 0/10 |
| p1 | B kartlarıyla | 0/10 | **9/10** |

- Skill'siz kod zaten A'ya yakın: A'nın kuralları yaygın Python tercihleridir. A'daki kazanç bu yüzden
  küçük (6'dan 10'a).
- Asıl kanıt B'dir: modelin kendiliğinden hiç uymadığı bir stile uyum 0'dan 9'a çıktı.
- B'de yarım kalan iki kural: B4 (iki hata print edilmeden yutuluyor) ve B7 (`os.path` yalnız testlerde).
- Kod yalnız okunarak puanlandı, çalıştırılmadı. Bu deney stili ölçer, kodun doğruluğunu ölçmez.

# Deney 5: Gerçek bir açık kaynak proje (TinyDB)

Önceki projeler sentetikti. Skill bu kez başkalarının yazdığı gerçek bir projede, TinyDB'de denendi ve 63
kart çıkardı. Kartlar: `habits/tinydb/`; ayrıntılı puanlama: `evaluation/results/results-tinydb.md`.

- **Kaynak:** <https://github.com/msiemens/tinydb>
- **İncelenen commit:** `8acf76cc753a0a2d9d7e607de0a921f905800453`
- **Lisans:** MIT. Kaynak kod bu repoya kopyalanmadı; kartlarda kısa alıntılar olduğu için lisans bildirimi
  [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md) dosyasındadır.

### Ne ölçüldü?

TinyDB'nin stil kuralları önceden yazılmadı, yani **cevap anahtarı yok**. Bu yüzden ölçülen şey bulma oranı
değil, **kart doğruluğudur**: yazılan kartların kaçını kod doğruluyor? Skill'in kaç alışkanlığı kaçırdığı bu
sayılardan anlaşılmaz ve sonuç, sentetik projelerin 10 üzerinden bulma puanıyla karşılaştırılamaz.

63 kart, `tinydb/` paketi ve `tests/` tamamen okundu; sayılabilen iddialar `ast` ve `tokenize` ile yeniden
sayıldı.

| Ölçü | Doğru | Yanlış |
|---|---|---|
| **Resmi:** `testing` dışındaki kartlar yalnız `tinydb/` paketine göre | **54/63 (%85,7)** | 9/63 (%14,3) |
| **Katı:** kapsamını yazmayan kartlara testler de karşı örnek sayılır | **45/63 (%71,4)** | 18/63 (%28,6) |

İki ölçünün farkı 9 karttır. Bu kartların kanıtı yalnız paketten geliyor ve pakette doğrular, ama "yalnız
paket" demiyorlar; testlerde karşı örnekleri var. Kartı okuyan asistan bu sınırı göremediği için katı ölçü
de önemlidir.

Resmi ölçüdeki 9 yanlış kartın 8'inde ana fikir doğru, bir ayrıntı yanlış; çoğunda kartın yazmadığı bir
karşı örnek var. Birinde (`dependencies-005`) ana fikrin kanıtı yetersiz: gösterilen üç satır tek bir `if`
bloğunda. Tekrar kart yok.

Değerlendirici, hiçbir karta girmeyen 7 alışkanlık da not etti. Bu liste eksiksiz olmadığı için bulma oranı
hesaplamaya yetmez.

### Geliştiricinin göz kontrolü

Rastgele seçilen 3 kartı geliştirici komutlarla kendisi de kontrol etti; üçü de tuttu.

| Kart | Neye bakıldı |
|---|---|
| `structure-004` | Yerleşik generic tiplerin kullanımı |
| `formatting-007` | `return` öncesi boş satır; yalnız 2 yere bakıldı |
| `testing-007` | Yalnız `parametrize` kısmı; assert'lerin gruplanması kontrol edilmedi |

Bu **küçük bir göz kontrolüdür**, bağımsız bir puanlama değildir. 63 karttan 3'ü, ikisi de kısmen kontrol
edildi; yukarıdaki oranları doğrulamaz.

### Bu deneyin sınırları

- Tek proje, tek çıkarma ve tek değerlendirici.
- Yanlışların çoğu tek bir karşı örneğe dayanıyor. Dört kartta karar tartışmalıydı ve kurala göre yanlış
  sayıldı.
- TinyDB herkese açık, bilinen bir projedir. Model onu eğitim verisinden tanıyor olabilir; bunun etkisi
  ölçülmedi.
- TinyDB kartlarıyla kod yazma denenmedi.

# Genel sınırlılıklar

- **v2, A ve B'ye bakılarak düzeltildi.** v1'in bu projelerdeki eksikleri bilinerek değiştirilen bir skill'in
  aynı projelerde 10 alması, genel olarak iyileştiğini göstermez. Daha bağımsız ölçüm project-c'dir.
- **project-c de tam bağımsız değil.** C'yi yazan oturum A ve B kurallarının özetini gördü; kurallar
  bunlardan etkilenmiş olabilir. Ayrıca C, v1 ile ölçülmedi; C'deki 10 puanın v2 değişikliklerinden geldiği
  söylenemez.
- **Yanlış kart oranları farklı yorumla hesaplandı.** v1, kartta yazılı istisnayı karşı örnek saydı; v2 ve C
  saymadı. %28 ile %11,8 doğrudan karşılaştırılamaz.
- **Her deneme tek sefer yapıldı.** Sonuçların tekrarda ne kadar değiştiği bilinmiyor; küçük farklar rastlantı
  olabilir.
- **Örnek projeleri de puanlamayı da Claude yaptı.** Aynı model ailesi kodu yazdı, kartları çıkardı ve
  puanladı; ortak eğilimler sonucu olduğundan iyi gösterebilir. Bağımsız bir insan puanlaması yok;
  geliştiricinin 3 TinyDB kartına bakması bunun yerini tutmaz.
- **Kör puanlamanın sınırı:** Adlar gizliydi, ama kodun stili hangi kartların kullanıldığını belli eder.
- **Karşılaştırma eksik:** Çıkarma, skill olmadan düz bir istemle denenmedi. Yazma deneyinde de skill, stil
  kurallarının doğrudan isteme yazılmasıyla karşılaştırılmadı.
- **Ölçek doldu:** v2 üç projede de 10/10 aldı; bu ölçek daha iyi bir skill'i artık ayırt edemez.
- **Küçük, çoğu sentetik ve yalnız Python:** Üç küçük sentetik proje, 30 kural ve tek bir yazma görevi.
  Bu projeler kurallara tutarlı uyacak biçimde yazıldı. Gerçek kodla tek deneme TinyDB'dir; orada da yalnız
  kart doğruluğu ölçüldü.
- **Yorum payı:** Bazı kararlar tartışmaya açık; her sonuç dosyası bunları ya da kullandığı yorumu yazıyor.
  Örneğin C'de sıkı uygulanan bir ölçüt gevşetilse yanlış kart 10 yerine 7 olurdu.
