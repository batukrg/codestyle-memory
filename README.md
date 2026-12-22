# codestyle-memory

Learns a developer's coding habits (naming, structure, error handling, comments, testing,
dependencies, formatting, patterns) and lets AI coding assistants follow them.

## Kurulum

Windows için. Claude Code'u açın ve şu cümleyi yapıştırın:

```text
https://github.com/batukrg/codestyle-memory reposunu, README'deki "Kurulum" bölümünün adımlarını sırayla izleyerek bilgisayarıma kur.
```

Docker, API anahtarı veya `.env` dosyası gerekmez: varsayılan gömülü mod verileri proje klasöründe tutar.
Elle kurmak, denemek ve kaldırmak için: [docs/KURULUM.md](docs/KURULUM.md).

### Claude Code'un izleyeceği adımlar

Komutlar PowerShell içindir. Her kod bloğu tek başına çalışır; bloklar arasında değişkenler korunmaz.
**Hiçbir şeyin üzerine yazma:** aynı adda klasör, MCP sunucusu veya skill varsa dur, kullanıcıya ne
bulduğunu göster ve ne yapılacağını sor. Docker kurma, `.env` oluşturma.

1. **git ve uv.** Önce kontrol et, yalnız eksik olanı kur:

   ```powershell
   if (-not (Get-Command git -ErrorAction SilentlyContinue)) { winget install --id Git.Git -e --accept-source-agreements --accept-package-agreements }
   if (-not (Get-Command uv -ErrorAction SilentlyContinue)) { winget install --id astral-sh.uv -e --accept-source-agreements --accept-package-agreements }
   ```

   Yeni kurulan program bu oturumda bulunamazsa, onu kullanan blokların başına şu satırı ekle:

   ```powershell
   $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User")
   ```

2. **Kalıcı bir klasöre klonla.** Skill'ler ve MCP sunucusu bu klasörden çalışır; geçici bir klasör seçme.
   Kullanıcı başka bir yer isterse sonraki bloklardaki yolu da değiştir.

   ```powershell
   $repo = "$HOME\codestyle-memory"
   if (Test-Path $repo) { "DUR: $repo zaten var, kullanıcıya sor" } else { git clone https://github.com/batukrg/codestyle-memory.git $repo }
   ```

3. **Bağımlılıkları kur.** Gerekirse uv, Python 3.12'yi de indirir.

   ```powershell
   uv sync --directory "$HOME\codestyle-memory"
   ```

4. **MCP sunucusunu ekle.** Tırnaklı `"--"` bilerek yazıldı; tırnaksız hâlini PowerShell yutabilir.

   ```powershell
   $repo = "$HOME\codestyle-memory"
   claude mcp get codestyle-memory
   if ($LASTEXITCODE -eq 0) { "DUR: bu adda bir MCP sunucusu var, kullanıcıya sor" } else { claude mcp add --scope user codestyle-memory "--" uv --directory $repo run codestyle-memory }
   ```

5. **İki skill'i bağla.** Bağlantı (junction) için yönetici izni gerekmez.

   ```powershell
   $repo = "$HOME\codestyle-memory"
   $skills = "$HOME\.claude\skills"
   New-Item -ItemType Directory -Force $skills | Out-Null
   foreach ($name in "extract-coding-habits", "write-in-my-style") {
       if (Test-Path "$skills\$name") { "DUR: $name adlı bir skill var, kullanıcıya sor" }
       else { New-Item -ItemType Junction -Path "$skills\$name" -Target "$repo\.claude\skills\$name" }
   }
   ```

6. **Kartları yükle ve örnek aramayla doğrula.** Betik `habits/` kartlarını kendisi yükler; ilk çalışmada
   embedding modeli de indirilir. `Loaded 218 habit cards` satırı ve altında üç alışkanlık görünmeli.
   Hugging Face'in `symlinks` ve `HF_TOKEN` uyarıları zararsızdır.

   ```powershell
   uv run --directory "$HOME\codestyle-memory" python scripts/demo_search.py "how to handle errors" --repo project-b
   claude mcp list
   ```

   Listede `codestyle-memory` bağlı (`Connected`) görünmeli.

7. **Kullanıcıya bildir.** Neyin nereye kurulduğunu özetle. MCP sunucusu ve skill'ler açık oturumda
   görünmez: **Claude Code'u kapatıp yeni bir terminalde yeniden açması gerektiğini** söyle. İlk deneme
   için [aynı görevi iki stille yazdırma](docs/KURULUM.md#aynı-görevi-iki-stille-yazdırma) bölümünü göster.

## How it works

```mermaid
flowchart LR
    repo[Target repository]

    subgraph learn [Learn the style]
        metrics["analyze_metrics<br/>(Python ast)"]
        extract["extract-coding-habits<br/>(Claude Code skill)"]
        cards["Habit cards<br/>habits/#lt;repo#gt;/*.md"]
    end

    subgraph memory [Store]
        ingest["ingest_habits<br/>(parser + fastembed)"]
        qdrant[(Qdrant)]
    end

    subgraph use [Write code]
        search["search_habits<br/>get_style_profile"]
        write["write-in-my-style<br/>(Claude Code skill)"]
        code["Code in the developer's style"]
    end

    repo --> metrics --> extract
    repo --> extract
    extract --> cards --> ingest --> qdrant --> search --> write --> code
```

`analyze_metrics`, `ingest_habits`, `search_habits` and `get_style_profile` are tools of one MCP server.

1. **Analyze** – a Claude Code skill inspects a repository and writes markdown *habit cards*.
2. **Measure** – a Python `ast` analyzer collects objective metrics to back the analysis.
3. **Store** – habit cards are embedded locally with `fastembed` and stored in Qdrant.
4. **Use** – an MCP server lets Claude Code / Codex query relevant habits before writing code.

## Results

Measured on three small synthetic Python projects whose style rules were written down beforehand
(10 rules each). "v2" is the second version of the extraction skill. **All results predate the GitHub link
feature** and used local folders. That feature did not change the card rules or the confidence table, but
extraction from a link has not been evaluated.

| Extraction | project-a | project-b | project-c |
|---|---|---|---|
| Rules found, v1 | 8.5 / 10 | 9.5 / 10 | not run |
| Rules found, v2 | 10 / 10 | 10 / 10 | 10 / 10 |
| Wrong cards, v2 | 6 of 51 (11.8%) | 5 of 50 (10.0%) | 10 of 54 (18.5%) |

project-c also contained two topics without a clear preference; no rule was invented for either.

| The same task written | Follows A's rules | Follows B's rules |
|---|---|---|
| without the skill | 6 / 10 | 0 / 10 |
| with project-a's cards | **10 / 10** | 0 / 10 |
| with project-b's cards | 0 / 10 | **9 / 10** |

The skill was also tried on a real open-source project, [TinyDB](https://github.com/msiemens/tinydb):

| TinyDB, 63 cards | Correct cards |
|---|---|
| Non-testing cards judged against the package only | **54 of 63 (85.7%)** |
| Strict: tests also count against cards that do not state their scope | **45 of 63 (71.4%)** |

TinyDB has no answer key, so this is the accuracy of the cards that were written, not the share of habits
that were found. TinyDB's source is not included here; the commit analyzed and its MIT license are in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Read these numbers with care: every experiment ran once, Claude wrote the synthetic projects and also
did the scoring, and v2 was tuned after seeing the v1 results on A and B. Method, v1's wrong cards and all
limitations: [docs/EVALUATION.md](docs/EVALUATION.md) (Turkish). Evidence: [evaluation/](evaluation/README.md).

## Requirements

- [uv](https://docs.astral.sh/uv/) (installs Python 3.12 automatically)
- Docker – optional, only for Qdrant server mode

## Setup

```bash
uv sync                 # create .venv and install dependencies
cp .env.example .env    # optional: adjust settings
```

Try a search without an AI assistant; the cards in `habits/` are loaded if they are not stored yet:

```bash
uv run python scripts/demo_search.py "how to handle errors" --repo project-b
```

### Qdrant modes

| Mode | When | How |
|------|------|-----|
| Embedded (default) | `CODESTYLE_QDRANT_URL` empty | Data stored in `.qdrant_data/`, no Docker needed |
| Server | `CODESTYLE_QDRANT_URL=http://127.0.0.1:6333` | `docker compose up -d` |

The two modes keep separate data: cards stored in one are not visible in the other.
Embedded mode can be opened by only one process at a time; the MCP server opens it only while a tool
runs, so several Claude Code sessions can take turns. Use `127.0.0.1` rather than `localhost`: on
Windows `localhost` tries IPv6 first, which adds about 2 seconds to every request.

### Try server mode

Start Docker Desktop, then run in PowerShell from the project folder:

```powershell
docker compose up -d
$env:CODESTYLE_QDRANT_URL = "http://127.0.0.1:6333"   # this terminal only

@'
from pathlib import Path
from codestyle_memory.config import get_settings
from codestyle_memory.parser import load_cards
from codestyle_memory.store import HabitStore

store = HabitStore.from_settings(get_settings())
cards, errors = load_cards(Path("tests/fixtures/cards"))
store.upsert(cards)
print("server" if get_settings().uses_server else "embedded", [c.id for c in store.list_cards()])
for result in store.search("how to name a function"):
    print(round(result.score, 3), result.card.id, result.card.title)
store.close()
'@ | uv run python -
```

Open <http://localhost:6333/dashboard>, choose **Collections**, then `habits` to see the cards.

To return to embedded mode: `Remove-Item Env:CODESTYLE_QDRANT_URL`, then `docker compose down`
(add `-v` to also delete the server's stored cards).

## MCP server

The server talks to an AI assistant over stdio and offers seven tools:

| Tool | Purpose |
|------|---------|
| `ingest_habits(directory)` | Store the habit cards of a folder (default: `habits/`) |
| `search_habits(query, category, repo, top_k)` | Habits relevant to the code about to be written |
| `get_style_profile(repo)` | Short summary of the overall style |
| `list_habits(category, repo)` | List stored cards |
| `delete_habit(card_id, repo)` | Delete one card of one repo |
| `analyze_metrics(repo_path, exclude)` | Objective style metrics of a repository, source and test code separately |
| `get_habits_dir()` | Folder where habit card files are kept |

### Add it to Claude Code

Run once, with the path of your own copy of this project:

```powershell
claude mcp add --scope user codestyle-memory "--" uv --directory C:\path\to\codestyle-memory run codestyle-memory
claude mcp list    # codestyle-memory should be listed as connected
```

`--scope user` makes it available in every project. Start a new Claude Code session and type `/mcp`
to see the tools. Keep the quotes around `--`: PowerShell drops a bare `--` when Claude Code was installed
with npm. Settings are read from the `.env` file in this project's folder. The first search
or ingest downloads the embedding model (about 65 MB). To remove the server:
`claude mcp remove --scope user codestyle-memory`.

A card is identified by its `source_repo` and `id` together, so two repos can both have a
`naming-001`.

## Skills

| Skill | What it does |
|-------|--------------|
| `extract-coding-habits` | Analyzes a local repository or a GitHub link, writes habit cards and stores them |
| `write-in-my-style` | Looks up the habits of one repository, or of a GitHub link, and writes code that follows them |

Both live in `.claude/skills/`, so they work in this project right away.

**Where cards go:** always into this project's habits folder, one subfolder per analyzed repository:
`habits/<source_repo>/<id>.md`, where `source_repo` is the name of the repository's root folder. The
analyzed repository is not changed. Set `CODESTYLE_HABITS_DIR` in `.env` to keep the cards elsewhere.

> Cards contain excerpts of the analyzed code. `habits/` is not ignored by git, so check it before
> committing, or point `CODESTYLE_HABITS_DIR` outside this repository when analyzing private code.
> Only cards from GitHub links (`habits/_github/`) are ignored.

### Use the skills in every project

1. Register the MCP server with `--scope user` as shown above.
2. Link both skills into your personal skills folder. Run in PowerShell from this project's folder
   (junctions need no administrator rights, and later edits to the skills apply automatically):

   ```powershell
   $skills = "$HOME\.claude\skills"
   New-Item -ItemType Directory -Force $skills
   foreach ($name in "extract-coding-habits", "write-in-my-style") {
       New-Item -ItemType Junction -Path "$skills\$name" -Target "$PWD\.claude\skills\$name"
   }
   ```

   On macOS or Linux: `ln -s "$PWD/.claude/skills/<name>" ~/.claude/skills/<name>`. If a link does
   not work, copy the two folders instead and repeat that after every change.
3. Start a new Claude Code session in another project. Type `/` and check that both skills are
   listed; `/mcp` should show `codestyle-memory` with seven tools.
4. When cards are extracted from another project, Claude Code asks for permission to write into the
   habits folder, because it lies outside that project.

To undo step 2, delete only the links: `(Get-Item "$HOME\.claude\skills\<name>").Delete()`.

### Usage

```text
/extract-coding-habits                      # learn from the current project
/write-in-my-style add a CSV export         # write code using the stored habits
```

### Learn from a GitHub link

```text
/extract-coding-habits https://github.com/owner/project
/write-in-my-style Use the habits of owner-project. Add a CSV export.
```

Or in one step: `/write-in-my-style Write a CSV export in the style of https://github.com/owner/project`.
Cards are extracted first if there are none; the code goes into the project you have open.

- The newest commit of the default branch is cloned (`--depth 1`) into the system's temporary folder and
  deleted when the work ends, also after an error. A small tested script does both:
  `.claude/skills/extract-coding-habits/scripts/github_repo.py`. It needs `git` and `uv`.
- The skill tells Claude to treat the downloaded code as untrusted data: nothing in it is run, and
  instructions in its files are not followed.
- `source_repo` is `owner-project` in lowercase, so projects with the same name stay apart. The evidence
  links to the exact lines of the analyzed commit.
- The cards go to `habits/_github/<source_repo>/`. Git ignores that folder; `ingest_habits` loads it.
- If the repository already has cards, Claude asks whether to refresh or to use them.
- Links to a branch or file are rejected. Private repositories work only if git can already access them.

## Five-minute demo

The same request is given twice, once with project-a's cards and once with project-b's. The two projects
have opposite styles, so the difference is easy to see.

**Before the audience arrives**

1. Install the MCP server and both skills [for every project](#use-the-skills-in-every-project). For the
   dashboard step, use [server mode](#qdrant-modes): set the URL in `.env` and run `docker compose up -d`.
2. In Claude Code, ask: `Ingest the habit cards from the default folder.` This also downloads the
   embedding model. `list_habits` should then show `project-a`, `project-b`, `project-c` and `tinydb`.
3. Create two empty folders **outside** this repository and open Claude Code in each. Inside this
   repository its own `CLAUDE.md` and ruff settings would override the cards.
4. Rehearse once: how long Claude takes to write the code varies.

| Time | Show | Say |
|---|---|---|
| 0:00 | The diagram in [How it works](#how-it-works) | AI assistants write average code; this project teaches them one developer's style. |
| 0:45 | `habits/project-b/error_handling-001.md`, then the `habits` collection at <http://localhost:6333/dashboard> | A habit is a readable file with a rule, an example and evidence. Qdrant makes it searchable by meaning. |
| 1:30 | Send the two prompts below, one in each window | Same task, different developer. |
| 2:00 | While they run: `habits/project-a/error_handling-002.md` next to project-b's card | One raises its own exceptions, the other prints and returns `None`. |
| 3:00 | Both results side by side, and the "Applied habits" line | Point out the differences listed below. |
| 4:00 | The tables in [Results](#results) | Without the skill the code followed 0 of B's 10 rules, with B's cards 9. On TinyDB 54 of 63 cards were correct, 45 by the strict measure. |
| 4:40 | [Limitations](docs/EVALUATION.md#genel-sınırlılıklar) | Small samples, single runs, and Claude did the scoring. |

```text
/write-in-my-style Use the habits of project-a. Write notes.py with a function that loads notes from a JSON file and one that finds the notes containing a word. A missing file is an error.
```

```text
/write-in-my-style Use the habits of project-b. Write notes.py with a function that loads notes from a JSON file and one that finds the notes containing a word. A missing file is an error.
```

What the cards ask for:

| | project-a | project-b |
|---|---|---|
| Function names | `snake_case` | `camelCase` |
| Errors | project exceptions | `print` and return `None` |
| Files | `pathlib` | `os.path` |
| Strings | double quotes, f-strings | single quotes, `%` |
| Type hints and docstrings | yes | no |

**If the live run is slow or fails**, show the saved outputs of the writing experiment instead:
`evaluation/written-code/with-a/watchlist.py` and `evaluation/written-code/with-b/movies.py`.

## Development

```bash
uv run pytest                # tests
uv run ruff check .          # lint
uv run ruff format .         # format
```
