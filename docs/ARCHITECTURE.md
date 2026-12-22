# Architecture

Approved plan. Update this file whenever the plan changes.

## Goal

Learn a developer's coding habits and make AI-written code follow them. No local LLM:
a Claude Code skill analyzes a repo and writes markdown **habit cards**; a Python `ast` analyzer
provides objective metrics; cards are embedded with `fastembed` and stored in Qdrant; an MCP server
lets Claude Code / Codex query habits before writing code.

## Data flow

```
target repo --(analyze_metrics: ast)--> metrics JSON
     \--(skill extract-coding-habits: Claude reads <=30 sampled files)--> <habits_dir>/<source_repo>/*.md
habits/*.md --(ingest_habits: parser -> HabitCard -> fastembed)--> Qdrant
                    (payload: id, category, title, confidence, evidence_count, source_repo, text)
Claude Code --(skill write-in-my-style)--> search_habits / get_style_profile --> code in user's style
```

## Folder layout

```
codestyle-memory/
  src/codestyle_memory/
    config.py              # Settings (pydantic-settings, env prefix CODESTYLE_)
    models.py              # Category, HabitCard
    parser.py              # markdown + frontmatter reading/validation
    metrics/__init__.py    # analyze_repo + analyzer registry by file extension
    metrics/base.py        # metric models, LanguageAnalyzer protocol, file search
    metrics/python_metrics.py
    embedding.py           # fastembed wrapper
    store.py               # Qdrant operations
    profile.py             # style profile summary (no LLM)
    server.py              # MCP server (stdio)
  .claude/skills/extract-coding-habits/SKILL.md
  .claude/skills/write-in-my-style/SKILL.md
  .claude/skills/extract-coding-habits/scripts/github_repo.py  # clone and delete a GitHub repo
  habits/                  # generated cards, one subfolder per source_repo
  habits/_github/          # cards extracted from GitHub links, ignored by git
  scripts/demo_search.py            # command-line search, loads the cards if needed
  tests/
  docs/                    # ARCHITECTURE, PROGRESS, DECISIONS, EVALUATION
  evaluation/              # evidence of the experiments (not linted, not tested, never edited)
  docker-compose.yml, pyproject.toml, README.md, CLAUDE.md, THIRD_PARTY_NOTICES.md
```

## Habit card format

Markdown file with YAML frontmatter. Content is **English** (embedding model is English-only).

````markdown
---
id: naming-001
category: naming        # naming | structure | error_handling | comments_docs | testing
                        # | dependencies | formatting | patterns
title: Short title
confidence: 0.6         # from the skill's table: adherence and evidence_count, max 0.9
evidence_count: 12      # how many places it was observed
source_repo: my-repo
---
## Rule
One clear instruction. Enforced by <tool> <rule codes>.   (only if a linter checks it)
## Example
```python
# code from the developer's repo
```
## Counter-example
```python
# how this developer does NOT write it
```
## Evidence
- src/app/module.py:12
- 12 of 14 functions
- Exceptions: src/app/legacy.py:8, src/app/legacy.py:21
````

The parser skips `Evidence` as a section, but it stays in the stored card text.

Parser also accepts Turkish headings `Kural` / `Örnek` / `Ters örnek` (case-insensitive, optional
trailing text such as "Example (from the developer's code)"). The whole card text is embedded.

## Modules

- **config.py** — `Settings`: `qdrant_url` (empty -> embedded mode), `qdrant_path` (`.qdrant_data`),
  `collection_name` (`habits`), `embedding_model` (`BAAI/bge-small-en-v1.5`), `habits_dir` (`habits`);
  `uses_server` property; cached `get_settings()`.
- **models.py** — `Category` (StrEnum, 8 values); `HabitCard` (frozen): id (pattern
  `^[a-z_]+-\d{3}$`), category, title, confidence 0..1, evidence_count >= 0, source_repo, rule
  (required), example and counter_example (optional, default empty), raw_text; `to_payload()`.
  The payload's `text` is `raw_text`, so a stored card can be re-parsed with `parse_card`.
- **parser.py** — `parse_card(text) -> HabitCard` (raises `CardParseError`); `load_cards(directory)`
  reads `*.md` recursively and returns valid cards plus `(path, error)` list so one bad card does not
  stop ingest; an id repeated within one `source_repo` is reported as an error. Frontmatter: manual `---` split +
  `yaml.safe_load`. Sections via `##` headings (ignored inside fenced code blocks); BOM and CRLF
  are normalized.
- **metrics/** — `analyze_repo(repo_path, exclude=()) -> list[RepoMetrics]`: finds code files, groups
  them by the analyzer registered for their extension (only `.py` in v1) and returns one result per
  language and `scope` (`source` or `tests`). Test code: a `test`/`tests` folder below the repo root,
  or a file named `test_*`, `*_test`, `tests` or `conftest`. `exclude` patterns without a slash match a
  name at any depth, with a slash the path from the repo root. `LanguageAnalyzer` protocol:
  `analyze(repo_path, files, scope, repo_files) -> RepoMetrics`; the shared file search skips
  `venv`, `node_modules`, `build`, `dist`, hidden folders and any folder with `pyvenv.cfg`.
  `RepoMetrics` is a Pydantic model (JSON via `model_dump`). Python analyzer (`ast`): naming style
  ratios (snake_case, single_word, camelCase, PascalCase, UPPER_CASE, other) for functions, variables
  (once per file; parameters and `self.x` included) and classes; avg/max function length; type-hint
  ratio (params, returns); docstring ratio (modules/classes/functions); import forms (`from` vs plain,
  relative) and top standard/third-party libraries by file count; quote characters of string literals
  (`tokenize`, because `ast` does not keep them; same result on Python 3.11 and 3.12+) and shares of
  f-strings, `%` and `.format` on literals; try blocks per 1000 non-blank lines
  and bare-except count. Files that do not parse are listed in `unparsed_files`, not fatal.
- **embedding.py** — `Embedder` wrapping `fastembed.TextEmbedding`; model loaded lazily, once per process; `embed(texts)` for
  cards, `embed_query(query)` for searches; `dim` (known without loading the model).
- **store.py** — `HabitStore(client, embedder, collection)`: opening it creates the collection or
  rejects one with a different vector size; `upsert(cards)` (point id = `uuid5` of
  `source_repo/id` -> same repo and id updates), `search(query, category, repo, top_k) -> list[SearchResult]` (card + score),
  `list_cards(category, repo)` (scroll, sorted by repo and id), `delete(card_id, repo) -> bool`, `close()`;
  `from_settings()` picks URL or path. Embedded mode locks its folder: one process at a time. A locked
  folder or unusable server raises `StoreUnavailableError` with a message saying what to do.
- **profile.py** — `build_style_profile(cards)`: markdown summary with the top 3 rules per category,
  ranked by confidence × evidence; the caller filters by repo.
- **server.py** — `MCPServer` (stdio); console script `codestyle-memory`. Opens the store for each
  tool call and closes it afterwards, one call at a time. Expected failures become `ToolError`
  (the SDK hides the text of any other exception from the client). Logs go to stderr.

## MCP tools

| Tool | Purpose |
|------|---------|
| `ingest_habits(directory=None)` | Read, validate, embed and upsert cards; same repo and id updates; default folder `habits_dir` |
| `search_habits(query, category=None, repo=None, top_k=5)` | Habits relevant to the code about to be written |
| `get_style_profile(repo=None)` | Short per-category style summary from all cards |
| `list_habits(category=None, repo=None)` | List stored cards |
| `delete_habit(card_id, repo)` | Delete one card of one repo |
| `analyze_metrics(repo_path, exclude=None)` | Static metrics as JSON, one entry per language and scope |
| `get_habits_dir()` | Absolute path of `habits_dir`, so skills can write cards from any project |

Folder arguments must be absolute paths.

Register with Claude Code:
`claude mcp add --scope user codestyle-memory -- uv --directory <path> run codestyle-memory`

## Skills

- **extract-coding-habits** — leave out fixtures, generated and copied code; call `analyze_metrics`
  (`source` for all categories, `tests` only for `testing`); sample <= 30 representative files; cover
  the basic preferences (common ones too) and the choices within the standard library; write English
  cards with real `path:line` evidence into `<habits_dir>/<source_repo>/`; name the linter that
  enforces a rule; take the confidence from a table; look for counter-examples to every card and name
  exceptions in the rule; verify the evidence; call `ingest_habits`. Cards of other repositories are
  never read.
- **write-in-my-style** — determine the `source_repo` (ask if unclear) and pass it as `repo` in every
  call to `get_style_profile` and `search_habits`; ignore cards that do not fit the task; the user's
  request beats project rules, which beat cards; end the answer with "Applied habits (<repo>): naming-001, ...".

Both skills also accept a GitHub link. `github_repo.py` (standard library and git only) reports the names
and existing cards (`info`), makes a shallow clone in the temporary folder (`clone`) and deletes it
(`remove`). The clone is untrusted data: nothing in it is run. The cards go to
`<habits_dir>/_github/<owner>-<repo>/` and their evidence links to the lines of the analyzed commit.
write-in-my-style runs the extraction first when the link has no cards.

`source_repo` is the name of the repository's root folder, or `<owner>-<repo>` in lowercase for a link.
Installation for all projects: README.

## Stages

Stop after each stage: summary, how to test, commit message (EN + TR). Never commit.

- **0** — Scaffold: git init, .gitignore, pyproject (uv, ruff, pytest), .python-version,
  docker-compose, .env.example, config.py + tests, README stub.
- **1** — `models.py`, `parser.py`, `tests/test_parser.py` + fixture cards (valid, missing field,
  bad category, confidence out of range, Turkish-heading alias).
- **2** — `embedding.py`, `store.py`, `tests/test_store.py` (`QdrantClient(":memory:")`, fake
  deterministic embedder for fast tests, one `slow` test with the real model).
- **3** — `metrics/`, `tests/test_python_metrics.py` with fixture repo under
  `tests/fixtures/sample_repo/` (deliberately messy, excluded from ruff).
- **4** — `profile.py`, `server.py`, `tests/test_server.py`; README: `claude mcp add ...`.
- **5** — source/test split and `exclude` in the metrics; `get_habits_dir`; two SKILL.md files (the
  example card is inside the skill); `tests/test_skills.py`.
- **6** — End-to-end demo on two synthetic projects with opposite styles (A/B) and one small
  open-source project. The style rules were kept in answer keys outside this repo while cards were
  extracted in clean sessions, then the number of rules found was measured. A third synthetic project
  (C, with two traps) was added because v2 of the skill was tuned on A and B. Same task with and
  without the skill; results in README and EVALUATION. The keys and all evidence are now in
  `evaluation/`. The open-source project is TinyDB; it has no answer key, so only the accuracy of its
  cards was measured, and its source is not copied here. The demo scenario is in README. Done.

## Verification (every stage)

`uv run ruff check .`, `uv run ruff format --check .`, `uv run pytest`.
