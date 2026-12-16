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
| Server | `CODESTYLE_QDRANT_URL=http://localhost:6333` | `docker compose up -d` |

## Development

```bash
uv run pytest                # tests
uv run ruff check .          # lint
uv run ruff format .         # format
```
