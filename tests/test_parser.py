from pathlib import Path

import pytest

from codestyle_memory.models import Category, HabitCard
from codestyle_memory.parser import CardParseError, load_cards, parse_card

CARDS_DIR = Path(__file__).parent / "fixtures" / "cards"


def read_fixture(name: str) -> str:
    return (CARDS_DIR / name).read_text(encoding="utf-8")


# --- parse_card: valid cards -------------------------------------------------


def test_valid_card_frontmatter_fields():
    card = parse_card(read_fixture("valid.md"))

    assert card.id == "naming-001"
    assert card.category is Category.NAMING
    assert card.title == "snake_case for functions and variables"
    assert card.confidence == 0.8
    assert card.evidence_count == 12
    assert card.source_repo == "my-repo"


def test_valid_card_sections():
    card = parse_card(read_fixture("valid.md"))

    assert card.rule == "Functions and variables use snake_case; classes use PascalCase."
    assert "def load_user_profile(user_id: int)" in card.example
    assert "def loadUserProfile(userId)" in card.counter_example
    assert "loadUserProfile" not in card.example


def test_raw_text_keeps_whole_card():
    text = read_fixture("valid.md")

    assert parse_card(text).raw_text == text


def test_turkish_headings_are_accepted_case_insensitive():
    card = parse_card(read_fixture("turkish_headings.md"))

    assert card.category is Category.ERROR_HANDLING
    assert card.rule.startswith("Only specific exception types are caught")
    assert "except FileNotFoundError:" in card.example
    assert "except:\n" in card.counter_example


def test_example_sections_are_optional():
    card = parse_card(read_fixture("missing_field.md").replace("title:", "confidence: 0.5\ntitle:"))

    assert card.example == ""
    assert card.counter_example == ""


def test_windows_line_endings_are_accepted():
    text = read_fixture("valid.md").replace("\n", "\r\n")

    card = parse_card(text)

    assert card.id == "naming-001"
    assert "\r" not in card.rule


def test_utf8_bom_is_ignored():
    card = parse_card("\ufeff" + read_fixture("valid.md"))

    assert card.id == "naming-001"


def test_unknown_sections_are_ignored():
    text = read_fixture("valid.md") + "\n## Notes\nSeen mostly in the api package.\n"

    card = parse_card(text)

    assert "api package" not in card.counter_example


# --- parse_card: invalid cards -----------------------------------------------


def test_missing_field_is_rejected():
    with pytest.raises(CardParseError, match="confidence"):
        parse_card(read_fixture("missing_field.md"))


def test_bad_category_is_rejected():
    with pytest.raises(CardParseError, match="category"):
        parse_card(read_fixture("bad_category.md"))


def test_confidence_out_of_range_is_rejected():
    with pytest.raises(CardParseError, match="confidence"):
        parse_card(read_fixture("confidence_out_of_range.md"))


def test_negative_evidence_count_is_rejected():
    text = read_fixture("valid.md").replace("evidence_count: 12", "evidence_count: -1")

    with pytest.raises(CardParseError, match="evidence_count"):
        parse_card(text)


@pytest.mark.parametrize("bad_id", ["Naming-001", "naming-1", "naming001", "naming-0001"])
def test_bad_id_format_is_rejected(bad_id):
    text = read_fixture("valid.md").replace("id: naming-001", f"id: {bad_id}")

    with pytest.raises(CardParseError, match="id"):
        parse_card(text)


def test_missing_frontmatter_is_rejected():
    with pytest.raises(CardParseError, match="frontmatter"):
        parse_card("## Rule\nNo frontmatter here.\n")


def test_unclosed_frontmatter_is_rejected():
    with pytest.raises(CardParseError, match="frontmatter"):
        parse_card("---\nid: naming-001\n## Rule\nNever closed.\n")


def test_invalid_yaml_is_rejected():
    text = read_fixture("valid.md").replace("title: snake_case", "title: [unclosed")

    with pytest.raises(CardParseError, match="YAML"):
        parse_card(text)


def test_frontmatter_must_be_a_mapping():
    with pytest.raises(CardParseError, match="mapping"):
        parse_card("---\n- just\n- a list\n---\n## Rule\nText.\n")


def test_missing_rule_section_is_rejected():
    text = read_fixture("valid.md").replace("## Rule\n", "## Summary\n")

    with pytest.raises(CardParseError, match="rule"):
        parse_card(text)


# --- HabitCard.to_payload ----------------------------------------------------


def test_payload_is_json_friendly_and_contains_text():
    card = parse_card(read_fixture("valid.md"))

    payload = card.to_payload()

    assert payload == {
        "id": "naming-001",
        "category": "naming",
        "title": "snake_case for functions and variables",
        "confidence": 0.8,
        "evidence_count": 12,
        "source_repo": "my-repo",
        "text": card.raw_text,
    }
    assert type(payload["category"]) is str


def test_payload_text_parses_back_to_same_card():
    card = parse_card(read_fixture("valid.md"))

    assert parse_card(card.to_payload()["text"]) == card


def test_card_is_immutable():
    card = parse_card(read_fixture("valid.md"))

    with pytest.raises(ValueError):
        card.confidence = 0.1  # type: ignore[misc]


def test_category_has_eight_values():
    assert {c.value for c in Category} == {
        "naming",
        "structure",
        "error_handling",
        "comments_docs",
        "testing",
        "dependencies",
        "formatting",
        "patterns",
    }


# --- load_cards --------------------------------------------------------------


def test_load_cards_separates_valid_and_invalid():
    cards, errors = load_cards(CARDS_DIR)

    assert sorted(card.id for card in cards) == ["error_handling-002", "naming-001"]
    assert all(isinstance(card, HabitCard) for card in cards)
    assert sorted(path.name for path, _ in errors) == [
        "bad_category.md",
        "confidence_out_of_range.md",
        "missing_field.md",
    ]
    assert all(message for _, message in errors)


def test_load_cards_reads_subfolders(tmp_path):
    repo_dir = tmp_path / "my-repo"
    repo_dir.mkdir()
    (repo_dir / "naming-001.md").write_text(read_fixture("valid.md"), encoding="utf-8")
    (repo_dir / "notes.txt").write_text("not a card", encoding="utf-8")

    cards, errors = load_cards(tmp_path)

    assert [card.id for card in cards] == ["naming-001"]
    assert errors == []


def test_load_cards_reports_duplicate_ids(tmp_path):
    (tmp_path / "a.md").write_text(read_fixture("valid.md"), encoding="utf-8")
    (tmp_path / "b.md").write_text(read_fixture("valid.md"), encoding="utf-8")

    cards, errors = load_cards(tmp_path)

    assert len(cards) == 1
    assert len(errors) == 1
    path, message = errors[0]
    assert path.name == "b.md"
    assert "duplicate" in message
    assert "a.md" in message


def test_load_cards_accepts_same_id_from_different_repos(tmp_path):
    text = read_fixture("valid.md")
    (tmp_path / "a.md").write_text(text, encoding="utf-8")
    (tmp_path / "b.md").write_text(text.replace("my-repo", "other-repo"), encoding="utf-8")

    cards, errors = load_cards(tmp_path)

    assert [(card.source_repo, card.id) for card in cards] == [
        ("my-repo", "naming-001"),
        ("other-repo", "naming-001"),
    ]
    assert errors == []


def test_load_cards_reports_undecodable_file(tmp_path):
    (tmp_path / "broken.md").write_bytes(b"\xff\xfe\x00not utf-8")

    cards, errors = load_cards(tmp_path)

    assert cards == []
    assert [path.name for path, _ in errors] == ["broken.md"]


def test_load_cards_missing_directory_raises(tmp_path):
    with pytest.raises(NotADirectoryError):
        load_cards(tmp_path / "does-not-exist")


def test_heading_inside_code_block_does_not_start_section():
    text = read_fixture("valid.md").replace(
        "def load_user_profile(",
        "## Rule: a code comment\ndef load_user_profile(",
    )

    card = parse_card(text)

    assert card.rule == "Functions and variables use snake_case; classes use PascalCase."
    assert "## Rule: a code comment" in card.example
