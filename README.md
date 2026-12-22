# codestyle-memory

Learns a developer's coding habits (naming, structure, error handling, comments, testing,
dependencies, formatting, patterns) and lets AI coding assistants follow them.

## How it works

```mermaid
flowchart LR
    repo[Target repository]

    subgraph learn [Learn the style]
        metrics["analyze_metrics<br/>(Python ast)"]
        extract["extract-coding-habits<br/>(Claude Code skill)"]
        cards["Habit cards<br/>habits/&lt;repo&gt;/*.md"]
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
(10 rules each). "v2" is the current version of the extraction skill.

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

Read these numbers with care: every experiment ran once, Claude wrote the sample projects and also did
the scoring, and v2 was tuned after seeing the v1 results on A and B. Method, v1's wrong cards and all
limitations: [docs/EVALUATION.md](docs/EVALUATION.md) (Turkish). Evidence: [evaluation/](evaluation/README.md).

## Requirements

- [uv](https://docs.astral.sh/uv/) (installs Python 3.12 automatically)
- Docker – optional, only for Qdrant server mode

## Setup

```bash
uv sync                 # create .venv and install dependencies
cp .env.example .env    # optional: adjust settings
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
claude mcp add --scope user codestyle-memory -- uv --directory C:\path\to\codestyle-memory run codestyle-memory
claude mcp list    # codestyle-memory should be listed as connected
```

`--scope user` makes it available in every project. Start a new Claude Code session and type `/mcp`
to see the tools. Settings are read from the `.env` file in this project's folder. The first search
or ingest downloads the embedding model (about 130 MB). To remove the server:
`claude mcp remove --scope user codestyle-memory`.

A card is identified by its `source_repo` and `id` together, so two repos can both have a
`naming-001`.

## Skills

| Skill | What it does |
|-------|--------------|
| `extract-coding-habits` | Analyzes a repository, writes habit cards and stores them |
| `write-in-my-style` | Looks up the habits of one repository and writes code that follows them |

Both live in `.claude/skills/`, so they work in this project right away.

**Where cards go:** always into this project's habits folder, one subfolder per analyzed repository:
`habits/<source_repo>/<id>.md`, where `source_repo` is the name of the repository's root folder. The
analyzed repository is not changed. Set `CODESTYLE_HABITS_DIR` in `.env` to keep the cards elsewhere.

> Cards contain excerpts of the analyzed code. `habits/` is not ignored by git, so check it before
> committing, or point `CODESTYLE_HABITS_DIR` outside this repository when analyzing private code.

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

## Development

```bash
uv run pytest                # tests
uv run ruff check .          # lint
uv run ruff format .         # format
```
