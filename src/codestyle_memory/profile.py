"""Summarize stored habit cards as a short style profile, without an LLM."""

from collections.abc import Sequence

from codestyle_memory.models import Category, HabitCard

_RULES_PER_CATEGORY = 3


def build_style_profile(cards: Sequence[HabitCard]) -> str:
    """Return a markdown summary with the strongest rules of each category.

    Rules are ranked by confidence times evidence count, so a habit seen many times comes before
    one that is equally certain but rare. Categories without cards are left out.
    """
    if not cards:
        return "No habit cards found."

    repos = ", ".join(sorted({card.source_repo for card in cards}))
    lines = ["# Style profile", "", f"Based on {len(cards)} habit cards from: {repos}"]
    for category in Category:
        in_category = [card for card in cards if card.category == category]
        if not in_category:
            continue
        strongest = sorted(in_category, key=_strength, reverse=True)[:_RULES_PER_CATEGORY]
        lines += ["", f"## {category.value} ({len(strongest)} of {len(in_category)})"]
        lines += [_describe(card) for card in strongest]
    return "\n".join(lines)


def _strength(card: HabitCard) -> float:
    """Return how well established a habit is."""
    return card.confidence * card.evidence_count


def _describe(card: HabitCard) -> str:
    """Return one bullet with the card's id, its rule on a single line, and its origin."""
    rule = " ".join(card.rule.split())
    return (
        f"- [{card.id}] {rule} "
        f"({card.source_repo}, confidence {card.confidence:g}, seen {card.evidence_count}x)"
    )
