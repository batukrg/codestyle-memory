# codestyle-memory

Learns a developer's coding habits (naming, structure, error handling, comments, testing,
dependencies, formatting, patterns) and lets AI coding assistants follow them.

> Work in progress. Full architecture, usage and demo sections are added in later stages.

## How it works (short)

1. **Analyze** – a Claude Code skill inspects a repository and writes markdown *habit cards*.
2. **Measure** – a Python `ast` analyzer collects objective metrics to back the analysis.
3. **Store** – habit cards are embedded locally with `fastembed` and stored in Qdrant.
4. **Use** – an MCP server lets Claude Code / Codex query relevant habits before writing code.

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

The server talks to an AI assistant over stdio and offers six tools:

| Tool | Purpose |
|------|---------|
| `ingest_habits(directory)` | Store the habit cards of a folder (default: `habits/`) |
| `search_habits(query, category, repo, top_k)` | Habits relevant to the code about to be written |
| `get_style_profile(repo)` | Short summary of the overall style |
| `list_habits(category, repo)` | List stored cards |
| `delete_habit(card_id, repo)` | Delete one card of one repo |
| `analyze_metrics(repo_path)` | Objective style metrics of a repository |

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

## Development

```bash
uv run pytest                # tests
uv run ruff check .          # lint
uv run ruff format .         # format
```
