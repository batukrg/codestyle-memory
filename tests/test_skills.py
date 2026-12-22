"""Keep the skill instructions in line with the card parser and the server's tools."""

import re
from pathlib import Path

import pytest
import yaml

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
