"""Keep the skill instructions in line with the card parser and the server's tools."""

import re
from pathlib import Path

import pytest
import yaml

import github_repo
from codestyle_memory.models import Category
from codestyle_memory.parser import parse_card
from test_server import TOOL_NAMES

SKILLS = Path(__file__).parents[1] / ".claude" / "skills"


def read_skill(name):
    return (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("name", ["extract-coding-habits", "write-in-my-style"])
def test_frontmatter_and_tool_names(name):
    text = read_skill(name)
    frontmatter = yaml.safe_load(text.split("---")[1])

    assert frontmatter["name"] == name
    assert frontmatter["description"].startswith("Use when")
    mentioned = set(re.findall(r"`(\w+_(?:habits?|metrics|profile|dir))\b", text))
    assert mentioned
    assert mentioned <= TOOL_NAMES


@pytest.mark.parametrize("name", ["extract-coding-habits", "write-in-my-style"])
def test_script_commands_match_the_script(name):
    commands = re.findall(r"github_repo\.py\"? (.+)$", read_skill(name), re.MULTILINE)

    assert commands
    for command in commands:
        github_repo.parse_args(re.sub(r"<[^>]+>|\"", "x", command).split())


def test_evidence_of_a_linked_repository_is_recognised_by_the_script(tmp_path):
    text = read_skill("extract-coding-habits")
    evidence = re.search(r"^```text\n(## Evidence\n.*?)^```$", text, re.DOTALL | re.MULTILINE)[1]
    repo = github_repo.parse_link("https://github.com/some-owner/my-repo")
    folder = Path(github_repo.describe(repo, tmp_path)["card_folder"])
    folder.mkdir(parents=True)
    (folder / "naming-001.md").write_text(evidence, encoding="utf-8")

    assert github_repo.describe(repo, tmp_path)["cards_from"] == [repo.url]


def test_card_template_is_accepted_by_the_parser():
    text = read_skill("extract-coding-habits")
    template = re.search(r"^````markdown\n(.*?)^````$", text, re.DOTALL | re.MULTILINE)[1]

    card = parse_card(template)

    assert "Enforced by" in card.rule  # search results show the rule, not the whole card
    assert card.example
    assert card.counter_example
    assert "## Evidence" in card.raw_text
    assert "Evidence" not in card.counter_example


def test_every_category_is_explained():
    text = read_skill("extract-coding-habits")

    assert all(f"`{category}`" in text for category in Category)


def read_card_template():
    text = read_skill("extract-coding-habits")
    return parse_card(re.search(r"^````markdown\n(.*?)^````$", text, re.DOTALL | re.MULTILINE)[1])


def read_confidence_table():
    """Return the confidences by lowest evidence count, columns from high to low adherence."""
    text = read_skill("extract-coding-habits")
    rows = re.findall(r"^\| (\d+)\S* \|(.*)\|$", text, re.MULTILINE)
    return {int(count): [float(cell) for cell in cells.split("|")] for count, cells in rows}


def test_confidence_needs_both_adherence_and_evidence():
    table = read_confidence_table()

    assert list(table) == [1, 3, 6, 15]
    assert all(row == sorted(row, reverse=True) for row in table.values())
    assert all(list(column) == sorted(column) for column in zip(*table.values(), strict=True))
    assert max(table[1]) <= 0.4
    assert max(table[3]) < 0.9


def test_card_template_follows_the_confidence_table():
    card = read_card_template()
    followed, total = map(int, re.search(r"(\d+) of (\d+)", card.raw_text).groups())
    table = read_confidence_table()
    row = table[max(count for count in table if count <= card.evidence_count)]

    assert followed == card.evidence_count
    assert card.confidence == row[0 if followed == total else 1 if followed / total >= 0.8 else 2]
