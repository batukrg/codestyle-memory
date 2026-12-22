---
id: error_handling-004
category: error_handling
title: "Turn expected lookup failures into a fallback value"
confidence: 0.4
evidence_count: 5
source_repo: tinydb
---
## Rule
When a lookup or conversion may fail in normal use, catch the error where it happens and continue with a neutral value (None, False, empty dict), usually without re-raising.

## Example
```python
try:
    return self.document_id_class(doc_id)
except (ValueError, TypeError):
    return None
```

## Evidence
- tinydb/table.py:451
- tinydb/table.py:838
- tinydb/table.py:873
- tinydb/queries.py:94
- tinydb/queries.py:273
- 5 of 7 except handlers
- Exceptions: tinydb/storages.py:152, tinydb/table.py:899
