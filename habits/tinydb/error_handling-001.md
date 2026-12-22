---
id: error_handling-001
category: error_handling
title: "Raise built-in exceptions only"
confidence: 0.9
evidence_count: 22
source_repo: tinydb
---
## Rule
Always raise built-in exception types (ValueError, RuntimeError, TypeError, KeyError). Never define custom exception classes.

## Example
```python
raise ValueError('Document is not a Mapping')
```

## Evidence
- tinydb/table.py:150
- tinydb/table.py:408
- tinydb/queries.py:45
- tinydb/utils.py:87
- tinydb/utils.py:134
- 22 of 22 raise statements that name an exception
- Exceptions: none found in all tinydb/*.py files
