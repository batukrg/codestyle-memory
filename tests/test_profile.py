from codestyle_memory.profile import build_style_profile
from helpers import make_card


def test_no_cards():
    assert build_style_profile([]) == "No habit cards found."


def test_profile_groups_rules_by_category():
    cards = [
        make_card("testing-001", "testing", "Use plain\nasserts.", "other"),
        make_card("naming-001", "naming", "Use snake_case."),
    ]

    assert build_style_profile(cards) == (
        "# Style profile\n\n"
        "Based on 2 habit cards from: my-repo, other\n\n"
        "## naming (1 of 1)\n"
        "- [naming-001] Use snake_case. (my-repo, confidence 0.8, seen 12x)\n\n"
        "## testing (1 of 1)\n"
        "- [testing-001] Use plain asserts. (other, confidence 0.8, seen 12x)"
    )


def test_strongest_rules_come_first_and_weakest_are_left_out():
    strengths = {"naming-001": (1.0, 2), "naming-002": (0.5, 40), "naming-003": (0.9, 10)}
    strengths["naming-004"] = (0.3, 1)
    cards = [
        make_card(card_id).model_copy(update={"confidence": confidence, "evidence_count": count})
        for card_id, (confidence, count) in strengths.items()
    ]

    profile = build_style_profile(cards)

    positions = [profile.index(card_id) for card_id in ("naming-002", "naming-003", "naming-001")]
    assert positions == sorted(positions)
    assert "naming-004" not in profile
    assert "## naming (3 of 4)" in profile
