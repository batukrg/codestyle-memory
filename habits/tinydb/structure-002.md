---
id: structure-002
category: structure
title: "Annotate return types of functions and methods"
confidence: 0.6
evidence_count: 64
source_repo: tinydb
---
## Rule
Usually annotate the return type of functions and methods, including `-> None`. Special methods and nested functions are not covered by this rule.

## Example
```python
def truncate(self) -> None:
```

## Evidence
- tinydb/table.py:738
- tinydb/database.py:135
- tinydb/queries.py:362
- tinydb/utils.py:62
- tinydb/storages.py:71
- 64 of 82 functions and methods that are neither special nor nested
- Exceptions: tinydb/middlewares.py:97, tinydb/middlewares.py:108, tinydb/mypy_plugin.py:38, tinydb/queries.py:28, tinydb/storages.py:16, tinydb/storages.py:142, tinydb/table.py:784, tinydb/table.py:844, tinydb/utils.py:21, tinydb/utils.py:150 and a few more
