---
id: structure-001
category: structure
title: "Annotate parameters of named functions"
confidence: 0.8
evidence_count: 108
source_repo: tinydb
---
## Rule
Annotate the parameters of functions and methods, but leave `*args` and `**kwargs` bare. This does not cover nested functions. Exceptions are mostly special methods and middleware code.

## Example
```python
def insert(self, document: Mapping) -> int:
```

## Evidence
- tinydb/table.py:140
- tinydb/storages.py:16
- tinydb/queries.py:373
- tinydb/operations.py:16
- tinydb/utils.py:78
- 108 of 123 parameters outside nested functions, without *args and **kwargs
- Exceptions: tinydb/database.py:251, tinydb/middlewares.py:21, tinydb/middlewares.py:108, tinydb/queries.py:28, tinydb/storages.py:84, tinydb/utils.py:57, tinydb/utils.py:84, tinydb/utils.py:143, tinydb/utils.py:150 and a few more
