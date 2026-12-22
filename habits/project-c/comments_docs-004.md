---
id: comments_docs-004
category: comments_docs
title: Write no comments
confidence: 0.7
evidence_count: 6
source_repo: project-c
---
## Rule
Do not write `#` comments. Explain code with names and the one-line docstring only.

## Example
```python
def find_level(spent_cents: int, *, limit_cents: int) -> str | None:
    """Decide how serious the spending of a category is"""
    if spent_cents > limit_cents:
        return EXCEEDED_LEVEL
    if spent_cents * FULL_PERCENT >= limit_cents * WARNING_PERCENT:
        return WARNING_LEVEL
    return None
```

## Evidence
- spending/budget.py:20
- spending/cli.py:31
- spending/parsing.py:14
- spending/storage.py:38
- spending/summary.py:34
- 6 of 6 source modules with code contain no `#` comment
- Exceptions: none found in all files of the scope
