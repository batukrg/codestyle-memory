# Deney kanıtları

`docs/EVALUATION.md` içindeki sonuçların dayandığı dosyalar. Kanıt oldukları için **değiştirilmez**;
ruff ve pytest bu klasörü atlar.

| Klasör | İçerik |
|---|---|
| `answer-keys/` | Cevap anahtarları: `answer-key.md` (A ve B), `answer-key-c.md` (C ve tuzaklar) |
| `results/` | Ayrıntılı puanlamalar: `results.md` (v1), `results-v2.md` (v2, A/B), `results-c.md`, `results-write.md`, `results-tinydb.md` |
| `projects/` | Kartların çıkarıldığı sentetik projeler: `project-a`, `project-b`, `project-c` |
| `v1-cards/` | v1'de çıkarılan kartlar (v2 kartları `habits/` altındadır) |
| `written-code/` | Yazma deneyinin üç çıktısı |

Dosyalar repo dışından değiştirilmeden kopyalandı. İçlerindeki eski yolların buradaki karşılığı:

| Eski yol | Yeni yol |
|---|---|
| `C:\SchoolProjects\codestyle-demo\` | `evaluation/projects/` |
| `C:\SchoolProjects\codestyle-eval-v2\habits\` | `habits/` |
| `blind/p1` | `evaluation/written-code/with-b/` (B kartlarıyla) |
| `blind/p2` | `evaluation/written-code/no-skill/` (skill'siz) |
| `blind/p3` | `evaluation/written-code/with-a/` (A kartlarıyla) |

TinyDB bunların dışındadır: `C:\SchoolProjects\codestyle-demo\tinydb` buraya **kopyalanmadı**. Kaynağı
<https://github.com/msiemens/tinydb>, incelenen commit `8acf76cc753a0a2d9d7e607de0a921f905800453`.
`results-tinydb.md` içindeki `tinydb/...` ve `tests/...` yolları bu commit'e göredir. Lisans bildirimi:
[`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md).

Cevap anahtarları artık repoda olduğu için bu projelerle yapılacak yeni bir çıkarma, oturum bu klasörü
görebiliyorsa geçerli bir ölçüm olmaz.
