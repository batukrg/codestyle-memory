---
id: comments_docs-002
category: comments_docs
title: "Write docstrings for modules and classes"
confidence: 0.8
evidence_count: 21
source_repo: tinydb
---
## Rule
Start every module and class with a docstring that says what it is. Exceptions: the mypy plugin and the version file.

## Example
```python
class CachingMiddleware(Middleware):
    """
    Add some caching to TinyDB.
```

## Evidence
- tinydb/middlewares.py:77
- tinydb/storages.py:1
- tinydb/utils.py:44
- tinydb/table.py:37
- tinydb/operations.py:1
- 21 of 24 modules and classes
- Exceptions: tinydb/mypy_plugin.py:1, tinydb/mypy_plugin.py:13, tinydb/version.py:1
