---
id: structure-006
category: structure
title: "Declare __all__ as a tuple"
confidence: 0.6
evidence_count: 5
source_repo: tinydb
---
## Rule
When a module declares `__all__`, write it as a tuple below the imports, not as a list. Not every module has one.

## Example
```python
__all__ = ('Storage', 'JSONStorage', 'MemoryStorage')
```

## Evidence
- tinydb/storages.py:13
- tinydb/queries.py:25
- tinydb/table.py:20
- tinydb/utils.py:14
- tinydb/__init__.py:33
- 5 of 5 __all__ declarations
- Exceptions: none found in all tinydb/*.py files
