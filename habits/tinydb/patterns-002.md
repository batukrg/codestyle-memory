---
id: patterns-002
category: patterns
title: "Compare with None by identity"
confidence: 0.9
evidence_count: 30
source_repo: tinydb
---
## Rule
Always test for None with `is None` or `is not None`, never with `==` or `!=`.

## Example
```python
if tables is None:
    # The database is empty
    return {}
```

## Evidence
- tinydb/table.py:831
- tinydb/database.py:191
- tinydb/queries.py:91
- tinydb/middlewares.py:101
- tinydb/utils.py:116
- 30 of 30 comparisons with None
- Exceptions: none found in all tinydb/*.py files
