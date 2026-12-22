---
id: structure-007
category: structure
title: "Expose computed or internal values as read-only properties"
confidence: 0.6
evidence_count: 5
source_repo: tinydb
---
## Rule
Expose internal or computed values through `@property` without a setter, not through public `get_x()` methods.

## Example
```python
@property
def name(self) -> str:
    """
    Get the table name.
    """
    return self._name
```

## Evidence
- tinydb/table.py:126
- tinydb/table.py:133
- tinydb/database.py:204
- tinydb/utils.py:61
- tinydb/utils.py:65
- 5 of 5 accessors without parameters
- Exceptions: none found in all tinydb/*.py files
