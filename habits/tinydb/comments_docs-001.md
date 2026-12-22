---
id: comments_docs-001
category: comments_docs
title: "Put docstring quotes on their own lines"
confidence: 0.8
evidence_count: 89
source_repo: tinydb
---
## Rule
Put the opening and the closing triple quotes of a docstring on their own lines, even when the text is one sentence. Exceptions are two private helpers.

## Example
```python
def clear_cache(self) -> None:
    """
    Clear the query cache.
    """
```

## Counter-example
```python
def clear_cache(self) -> None:
    """Clear the query cache."""
```

## Evidence
- tinydb/table.py:759
- tinydb/database.py:88
- tinydb/utils.py:1
- tinydb/middlewares.py:121
- tinydb/operations.py:17
- 89 of 91 docstrings in the package
- Exceptions: tinydb/table.py:435, tinydb/table.py:455
