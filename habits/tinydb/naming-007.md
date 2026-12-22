---
id: naming-007
category: naming
title: "Prefix internal instance state with an underscore"
confidence: 0.6
evidence_count: 15
source_repo: tinydb
---
## Rule
Usually prefix instance attributes that hold internal state with one underscore. Leave the prefix off for state that callers may read directly, such as a document ID.

## Example
```python
self._storage = storage
self._name = name
```

## Evidence
- tinydb/table.py:106
- tinydb/table.py:107
- tinydb/queries.py:90
- tinydb/storages.py:120
- tinydb/middlewares.py:94
- 15 of 23 distinct instance attributes per class
- Exceptions: tinydb/middlewares.py:23, tinydb/middlewares.py:93, tinydb/mypy_plugin.py:17, tinydb/storages.py:106, tinydb/storages.py:175, tinydb/table.py:33, tinydb/utils.py:58, tinydb/utils.py:59
