# Değerlendirme

`extract-coding-habits` skill'i bir projenin kod stilini ne kadar doğru buluyor? Bu belge ilk deneyi (v1)
anlatır.

**Kısa sonuç (v1, 2026-12-22):** Skill, project-a'da 10 üzerinden **8,5**, project-b'de **9,5** puan aldı.
Hiçbir kural tamamen kaçırılmadı. Kartların project-a'da %28'i, project-b'de %12'si yanlış sayıldı.
A5 kuralının sonucu skill'deki örnek karttan etkilenmiş olabilir (bkz. [Örnek kart sızıntısı](#örnek-kart-sızıntısı-a5)).

## Deneyin kurulumu

- **Projeler:** Aynı konuda (kütüphane yönetimi) iki küçük sentetik Python projesi. Stilleri bilerek
  zıt yazıldı. Her birinde 6 kaynak modül ve testler var. Konum: `C:\SchoolProjects\codestyle-demo\`.
- **Cevap anahtarı:** Her proje için önceden yazılmış 10 stil kuralı (A1-A10, B1-B10) ve puanlama
  ölçütleri. Bu repoda **bulunmaz**; konumu `C:\SchoolProjects\codestyle-answer-key\answer-key.md`.
  Ayrıntılı puanlama aynı klasördeki `results.md` dosyasındadır.
- **Çıkarma:** Kartlar, `extract-coding-habits` skill'inin `cde8808` commit'indeki hâliyle çıkarıldı.
  Plana göre bu iş, anahtarı görmeyen temiz bir oturumda yapılır (karar 26).
- **Çıktı:** Proje başına 25 kart: `habits/project-a/` ve `habits/project-b/`. Kartlar v1'in kanıtıdır,
  sonradan düzeltilmez.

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

## Sınırlılıklar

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
- **Yalnız çıkarma ölçüldü:** Kartların, yazılan kodu gerçekten bu stile yaklaştırıp yaklaştırmadığı
  (`write-in-my-style`) henüz denenmedi.
- **Sürüm takibi yok:** Demo projeleri ve cevap anahtarı git deposu değil. Değişirlerse v1'in satır
  numaraları ve puanları doğrulanamaz.
- **Aynı projelerle tekrar temiz olmaz:** Skill, kart klasöründe eski kart bulursa önce onları okuyor. Bu
  belge de anahtardaki bazı kuralları anlatıyor. Ayrıca v1 sonuçlarına göre düzeltilen bir skill'in aynı
  projelerde iyileşmesi, genel olarak iyileştiğini göstermez. Sonraki ölçümde çıkarma oturumu bu
  belgeyi ve v1 kartlarını görmemeli, mümkünse yeni projeler de kullanılmalıdır.

## v2 hazırlığı

v1 bulgularına göre skill ve `analyze_metrics` değiştirildi (2026-12-22). **v2 ile henüz kart
çıkarılmadı; aşağıdakilerin sonucu iyileştirdiği ölçülmedi.** Yukarıdaki skill açıklamaları v1'e
(`cde8808`) aittir.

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
