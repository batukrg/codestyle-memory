---
id: formatting-003
category: formatting
title: "Keep lines within 79 characters"
confidence: 0.8
evidence_count: 2376
source_repo: tinydb
---
## Rule
Usually keep code, comments and docstrings within 79 characters. A few signatures, conditions and messages are longer. pycodestyle is a dev dependency, but no configuration runs it.

## Example
```python
return self._generate_test(
    lambda value: value == rhs,
    ('==', self._path, freeze(rhs))
)
```

## Evidence
- tinydb/queries.py:292
- tinydb/table.py:410
- tinydb/table.py:7
- tinydb/table.py:852
- 2376 of 2395 lines in the package
- Exceptions: 19 lines, for example tinydb/storages.py:84, tinydb/storages.py:116, tinydb/database.py:106, tinydb/table.py:621, tinydb/operations.py:26
