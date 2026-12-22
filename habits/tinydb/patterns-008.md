---
id: patterns-008
category: patterns
title: "Route all table writes through one update method"
confidence: 0.7
evidence_count: 10
source_repo: tinydb
---
## Rule
In the table class, make every change by passing a callback (nested `updater` function or lambda) to the single private method that reads, changes and writes the storage. Never write to the storage from another table method.

## Example
```python
def updater(table: dict):
    for doc_id in list(table.keys()):
        updated_ids.append(doc_id)
        perform_update(table, doc_id)

self._update_table(updater)
```

## Evidence
- tinydb/table.py:176
- tinydb/table.py:232
- tinydb/table.py:565
- tinydb/table.py:702
- tinydb/table.py:744
- 10 of 10 places in tinydb/table.py that change table data
- Exceptions: none found in tinydb/table.py
