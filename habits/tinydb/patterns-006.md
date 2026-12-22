---
id: patterns-006
category: patterns
title: "Call super() without arguments"
confidence: 0.7
evidence_count: 7
source_repo: tinydb
---
## Rule
Always call the parent implementation with `super()` without arguments, never by class name.

## Example
```python
super().__init__(storage_cls)
```

## Evidence
- tinydb/middlewares.py:90
- tinydb/storages.py:103
- tinydb/queries.py:201
- tinydb/table.py:32
- tinydb/mypy_plugin.py:15
- 7 of 7 calls to a parent implementation
- Exceptions: none found in all tinydb/*.py files
