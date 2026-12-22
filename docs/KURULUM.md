# Kurulum ve deneme

Komutlar Windows PowerShell içindir ve sırayla yapıştırılabilir. Docker gerekmez. En kolay yol, kurulumu
[Claude Code'a yaptırmaktır](../README.md#kurulum); bu sayfa elle yapmak isteyenler içindir.

## Elle kurulum

**1. git ve uv.** Kurulu olanı atlayın, sonra yeni bir PowerShell açın.

```powershell
winget install --id Git.Git -e
winget install --id astral-sh.uv -e
```

**2. Proje.** Klasör kalıcı olmalı; MCP sunucusu ve skill'ler buradan çalışır.

```powershell
cd $HOME
git clone https://github.com/batukrg/codestyle-memory.git
cd codestyle-memory
uv sync
```

**3. Kartları yükleyin ve arama yapın.** İlk çalışmada embedding modeli de iner
(yaklaşık 65 MB); Hugging Face'in `symlinks` ve `HF_TOKEN` uyarıları zararsızdır.

```powershell
uv run python scripts/demo_search.py "how to handle errors" --repo project-b
```

`Loaded 218 habit cards` satırını ve üç alışkanlığı görmelisiniz. `--repo project-a` ile karşılaştırın.

**4. Claude Code'a ekleyin** (proje klasöründeyken). Aynı adda bir MCP sunucusu veya skill varsa komutlar
onu değiştirmez, hata verir.

```powershell
claude mcp add --scope user codestyle-memory "--" uv --directory "$PWD" run codestyle-memory

$skills = "$HOME\.claude\skills"
New-Item -ItemType Directory -Force $skills | Out-Null
foreach ($name in "extract-coding-habits", "write-in-my-style") {
    New-Item -ItemType Junction -Path "$skills\$name" -Target "$PWD\.claude\skills\$name"
}
```

**5. Claude Code'u kapatıp yeniden açın.** `/mcp` yazınca `codestyle-memory` yedi araçla, `/` yazınca iki
skill listelenmeli.

## Testleri çalıştırma

Proje klasöründe:

```powershell
uv run pytest
uv run pytest -m "not slow"    # embedding modelini kullanmayan hızlı testler
```

## Aynı görevi iki stille yazdırma

project-a ve project-b bilerek zıt stillerde yazıldı. Denemeyi bu reponun **dışında**, boş klasörlerde
yapın; içeride projenin kendi kuralları kartların önüne geçer.

Birinci PowerShell penceresi, ardından Claude Code'a yazılacak istek:

```powershell
mkdir "$HOME\stil-a"; cd "$HOME\stil-a"; claude
```

```text
/write-in-my-style Use the habits of project-a. Write notes.py with a function that loads notes from a JSON file and one that finds the notes containing a word. A missing file is an error.
```

İkinci PowerShell penceresi:

```powershell
mkdir "$HOME\stil-b"; cd "$HOME\stil-b"; claude
```

```text
/write-in-my-style Use the habits of project-b. Write notes.py with a function that loads notes from a JSON file and one that finds the notes containing a word. A missing file is an error.
```

İki `notes.py` arasında beklenen farklar:

| | project-a | project-b |
|---|---|---|
| Fonksiyon adları | `snake_case` | `camelCase` |
| Hatalar | projeye özel exception | `print` ve `None` döndürme |
| Dosyalar | `pathlib` | `os.path` |
| Metinler | çift tırnak, f-string | tek tırnak, `%` |
| Type hint ve docstring | var | yok |

## Kendi projenizden kart çıkarma

Python projenizin klasöründe Claude Code'u açın:

```text
/extract-coding-habits
```

Kartlar analiz edilen projeye değil, `codestyle-memory\habits\<proje-adı>\` klasörüne yazılır; Claude bu
klasöre yazmak için izin ister. Ardından aynı projede:

```text
/write-in-my-style <yazdırmak istediğiniz kod>
```

Kartlar analiz edilen koddan kısa alıntılar içerir. Özel bir projeden çıkan kartları paylaşmadan önce
kontrol edin.

## GitHub linkinden kart çıkarma

Repoyu elle indirmeden, herhangi bir projede:

```text
/extract-coding-habits https://github.com/kullanici/proje
```

Claude repoyu geçici klasöre indirir, kartları çıkarıp yükler ve indirdiğini siler. İndirilen kodu
çalıştırmaz. Sonunda `source_repo` adını (`kullanici-proje`, küçük harfle) ve kullanacağınız komutu gösterir:

```text
/write-in-my-style Use the habits of kullanici-proje. <yazdırmak istediğiniz kod>
```

İkisi tek istekle de olur; kart yoksa önce çıkarılır, kod açık olan projenize yazılır:

```text
/write-in-my-style https://github.com/kullanici/proje stilinde, notları JSON dosyasından okuyan bir fonksiyon yaz
```

Aynı reponun kartları varsa `/extract-coding-habits` yenilemek mi, mevcutları kullanmak mı istediğinizi
sorar. Bu kartlar `habits\_github\` klasöründedir ve git'e girmez. Dal veya dosya linki değil, reponun ana
adresini verin.

README ve `EVALUATION.md` içindeki deney sonuçları bu özellikten önceki sürüme aittir; linkten çıkarma ayrıca
ölçülmedi.

## Kaldırma

Önce Claude Code'u kapatın. Skill döngüsü yalnız bu projeye giden bağlantıları siler, gösterdikleri
dosyalara dokunmaz.

```powershell
claude mcp remove --scope user codestyle-memory

foreach ($name in "extract-coding-habits", "write-in-my-style") {
    $link = Get-Item "$HOME\.claude\skills\$name" -ErrorAction SilentlyContinue
    if ($link.LinkType -eq "Junction" -and "$($link.Target)" -like "*codestyle-memory*") { $link.Delete() }
}
```

**Dikkat:** Proje klasörünü silmek kartları ve veritabanını da siler. Kendi kartlarınızı saklayacaksanız
önce `habits` klasörünü başka bir yere kopyalayın.

```powershell
cd $HOME
Remove-Item -Recurse -Force "$HOME\codestyle-memory"
Remove-Item -Recurse -Force "$HOME\stil-a", "$HOME\stil-b" -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force "$env:TEMP\fastembed_cache" -ErrorAction SilentlyContinue    # embedding modeli
```

git ve uv başka projelerde de kullanılabildiği için burada kaldırılmaz.
