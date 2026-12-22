---
id: formatting-008
category: formatting
title: "Put a blank line after a class docstring"
confidence: 0.6
evidence_count: 12
source_repo: tinydb
---
## Rule
Separate a class docstring from the first member with one blank line. Exception: the protocol class.

## Example
```python
class MemoryStorage(Storage):
    """
    Store the data as JSON in memory.
    """

    def __init__(self):
```

## Evidence
- tinydb/storages.py:165
- tinydb/table.py:24
- tinydb/database.py:18
- tinydb/utils.py:121
- 12 of 13 class docstrings
- Exceptions: tinydb/queries.py:67
