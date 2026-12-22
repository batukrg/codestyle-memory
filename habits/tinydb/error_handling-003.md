---
id: error_handling-003
category: error_handling
title: "Keep one statement in try and catch exact types"
confidence: 0.6
evidence_count: 6
source_repo: tinydb
---
## Rule
Put only the one statement that can fail into the `try` body and name the exact exception types. Exception: a cleanup handler that resets state for any failure and re-raises.

## Example
```python
try:
    table = tables[self.name]
except KeyError:
    # The table does not exist yet, so it is empty
    return {}
```

## Evidence
- tinydb/table.py:836
- tinydb/table.py:449
- tinydb/table.py:871
- tinydb/queries.py:92
- tinydb/storages.py:150
- 6 of 7 try blocks
- Exceptions: tinydb/table.py:864
