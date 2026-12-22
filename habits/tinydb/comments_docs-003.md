---
id: comments_docs-003
category: comments_docs
title: "Write docstrings for public functions and methods"
confidence: 0.8
evidence_count: 44
source_repo: tinydb
---
## Rule
Give public functions and methods a docstring. Exception: methods that only implement or override a base class or interface. Trivial accessors are sometimes left bare too.

## Example
```python
def count(self, cond: QueryLike) -> int:
    """
    Count the documents matching a query.

    :param cond: the condition use
    """
```

## Evidence
- tinydb/table.py:749
- tinydb/storages.py:16
- tinydb/utils.py:150
- tinydb/operations.py:16
- tinydb/database.py:111
- 44 of 51 public functions and methods that are not overrides, overloads or nested
- Exceptions: tinydb/mypy_plugin.py:38, tinydb/queries.py:28, tinydb/queries.py:100, tinydb/queries.py:527, tinydb/utils.py:62, tinydb/utils.py:66, tinydb/utils.py:106
