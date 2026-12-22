"""Test doubles and builders shared by several test files."""

import re
import zlib

from codestyle_memory.parser import parse_card


class FakeEmbedder:
    """Deterministic bag-of-words vectors: texts sharing words are similar."""

    def __init__(self, dim=256):
        self.dim = dim

    def embed(self, texts):
        return [self.embed_query(text) for text in texts]

    def embed_query(self, query):
        vector = [0.0] * self.dim
        for word in re.findall(r"\w+", query.lower()):
            vector[zlib.crc32(word.encode()) % self.dim] += 1.0
        return vector


def make_card(card_id="naming-001", category="naming", rule="Use snake_case.", repo="my-repo"):
    return parse_card(
        f"---\nid: {card_id}\ncategory: {category}\ntitle: Title of {card_id}\n"
        f"confidence: 0.8\nevidence_count: 12\nsource_repo: {repo}\n---\n## Rule\n{rule}\n"
    )
