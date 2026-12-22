---
id: patterns-005
category: patterns
title: "Test membership against a tuple literal"
confidence: 0.6
evidence_count: 3
source_repo: tinydb
---
## Rule
Write a small fixed set of allowed values as an inline tuple literal, not as a set, list or Enum.

## Example
```python
if access_mode not in ('r', 'rb', 'r+', 'rb+'):
```

## Evidence
- tinydb/storages.py:108
- tinydb/queries.py:219
- tinydb/storages.py:116
- 3 of 3 fixed value sets that are tested or looped over
- Exceptions: none found in all tinydb/*.py files
