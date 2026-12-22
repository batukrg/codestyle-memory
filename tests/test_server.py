import asyncio
import shutil
import sys
from pathlib import Path

import pytest
from mcp import Client, StdioServerParameters
from mcp.client.stdio import stdio_client

from codestyle_memory import server
from codestyle_memory import store as store_module
from codestyle_memory.config import Settings
from codestyle_memory.store import HabitStore
from helpers import FakeEmbedder

FIXTURES = Path(__file__).parent / "fixtures"
SAMPLE_REPO = FIXTURES / "sample_repo"
TOOL_NAMES = {
    "ingest_habits",
    "search_habits",
    "get_style_profile",
    "list_habits",
    "delete_habit",
    "analyze_metrics",
    "get_habits_dir",
}


@pytest.fixture
def settings(tmp_path, monkeypatch):
    """Point the server at an empty embedded database and a habits folder with one card."""
    habits_dir = tmp_path / "habits"
    habits_dir.mkdir()
    shutil.copy(FIXTURES / "cards" / "valid.md", habits_dir)
    settings = Settings(
        _env_file=None, qdrant_url=None, qdrant_path=tmp_path / "db", habits_dir=habits_dir
    )
    monkeypatch.setattr(server, "get_settings", lambda: settings)
    monkeypatch.setattr(store_module, "Embedder", lambda model_name: FakeEmbedder())
    return settings


def call(tool, **arguments):
    """Call a tool through an in-process MCP client."""

    async def run():
        async with Client(server.mcp) as client:
            return await client.call_tool(tool, arguments)

    return asyncio.run(run())


def value(result):
    assert not result.is_error, result.content
    return result.structured_content["result"]


def error(result):
    assert result.is_error
    return result.content[0].text


# --- tools -------------------------------------------------------------------


def test_every_tool_and_parameter_is_described():
    async def run():
        async with Client(server.mcp) as client:
            return (await client.list_tools()).tools

    tools = asyncio.run(run())

    assert {tool.name for tool in tools} == TOOL_NAMES
    for tool in tools:
        assert tool.description
        for parameter in tool.input_schema["properties"].values():
            assert parameter["description"]


def test_ingested_habit_can_be_listed_searched_profiled_and_deleted(settings):
    assert call("ingest_habits").structured_content == {"ingested": ["naming-001"], "rejected": []}

    assert [habit["id"] for habit in value(call("list_habits"))] == ["naming-001"]
    assert value(call("list_habits", category="testing")) == []
    found = value(call("search_habits", query="snake_case functions", category="naming"))
    assert found[0]["rule"].startswith("Functions and variables use snake_case")
    assert "load_user_profile" in found[0]["example"]
    assert "[naming-001]" in value(call("get_style_profile"))
    assert value(call("get_style_profile", repo="unknown")) == "No habit cards found."

    assert value(call("delete_habit", card_id="naming-001", repo="my-repo")) == (
        "Deleted naming-001 of my-repo."
    )
    assert value(call("list_habits")) == []


def test_same_id_from_two_repos_is_filtered_and_deleted_separately(settings):
    text = (FIXTURES / "cards" / "valid.md").read_text(encoding="utf-8")
    second = text.replace("source_repo: my-repo", "source_repo: other")
    (settings.habits_dir / "second.md").write_text(second, encoding="utf-8")
    assert call("ingest_habits").structured_content["rejected"] == []

    def repos(tool, **arguments):
        return [habit["source_repo"] for habit in value(call(tool, **arguments))]

    assert repos("list_habits") == ["my-repo", "other"]
    assert repos("list_habits", repo="other") == ["other"]
    assert repos("search_habits", query="function names", repo="other") == ["other"]

    assert call("delete_habit", card_id="naming-001").is_error  # repo is required
    assert not call("delete_habit", card_id="naming-001", repo="other").is_error
    assert repos("list_habits") == ["my-repo"]


def test_ingest_reports_rejected_files(settings):
    result = call("ingest_habits", directory=str(FIXTURES / "cards")).structured_content

    assert "naming-001" in result["ingested"]
    assert any("bad_category.md: category" in line for line in result["rejected"])


def test_analyze_metrics_returns_one_entry_per_language():
    [metrics] = value(call("analyze_metrics", repo_path=str(SAMPLE_REPO)))

    assert metrics["language"] == "python"
    assert metrics["type_hints"]["parameters"]["ratio"] is not None


def test_analyze_metrics_accepts_exclude_patterns():
    [metrics] = value(
        call("analyze_metrics", repo_path=str(SAMPLE_REPO), exclude=["legacy.py", "broken.py"])
    )

    assert (metrics["scope"], metrics["file_count"]) == ("source", 2)
    assert metrics["unparsed_files"] == []


def test_habits_dir_is_absolute_even_when_configured_as_relative(settings, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    settings.habits_dir = Path("habits")

    assert value(call("get_habits_dir")) == str(tmp_path / "habits")


def test_parallel_calls_share_the_embedded_database(settings):
    async def run():
        async with Client(server.mcp) as client:
            return await asyncio.gather(*(client.call_tool("list_habits", {}) for _ in range(5)))

    assert not any(result.is_error for result in asyncio.run(run()))


# --- errors the assistant can act on -----------------------------------------


def test_locked_database_is_explained(settings):
    other = HabitStore.from_settings(settings)

    message = error(call("list_habits"))

    other.close()
    assert "in use by another process" in message
    assert "CODESTYLE_QDRANT_URL" in message
    assert not call("list_habits").is_error


def test_deleting_unknown_id_is_an_error(settings):
    message = error(call("delete_habit", card_id="naming-999", repo="my-repo"))

    assert "no habit card with id 'naming-999' in repo 'my-repo'" in message


@pytest.mark.parametrize(
    ("tool", "parameter"), [("analyze_metrics", "repo_path"), ("ingest_habits", "directory")]
)
def test_bad_folders_are_rejected(tool, parameter, settings, tmp_path):
    assert "pass an absolute path" in error(call(tool, **{parameter: "."}))
    assert "not a directory" in error(call(tool, **{parameter: str(tmp_path / "missing")}))


# --- real server process -----------------------------------------------------


def test_server_works_over_stdio(tmp_path):
    command = shutil.which("codestyle-memory", path=str(Path(sys.executable).parent))
    assert command, "console script is missing; run 'uv sync'"
    parameters = StdioServerParameters(
        command=command,
        cwd=tmp_path,
        env={"CODESTYLE_QDRANT_URL": "", "CODESTYLE_QDRANT_PATH": str(tmp_path / "db")},
    )

    async def run():
        async with Client(stdio_client(parameters)) as client:
            tools = (await client.list_tools()).tools
            metrics = await client.call_tool("analyze_metrics", {"repo_path": str(SAMPLE_REPO)})
            habits = await client.call_tool("list_habits", {})
            return tools, metrics, habits

    tools, metrics, habits = asyncio.run(run())

    assert {tool.name for tool in tools} == TOOL_NAMES
    assert value(metrics)[0]["language"] == "python"
    assert value(habits) == []
