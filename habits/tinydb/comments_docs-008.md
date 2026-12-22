---
id: comments_docs-008
category: comments_docs
title: "Show usage in docstrings with doctest prompts"
confidence: 0.8
evidence_count: 19
source_repo: tinydb
---
## Rule
Show usage examples in docstrings as `>>>` prompts. Exception: explanatory snippets in two long docstrings use `::` blocks.

## Example
```python
"""
Test for a dict where a provided key exists.

>>> Query().f1.exists()
"""
```

## Evidence
- tinydb/queries.py:366
- tinydb/queries.py:288
- tinydb/utils.py:25
- tinydb/operations.py:6
- tinydb/database.py:264
- 19 of 21 docstrings with usage examples
- Exceptions: tinydb/database.py:222, tinydb/middlewares.py:29
