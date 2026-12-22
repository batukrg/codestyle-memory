---
id: structure-008
category: structure
title: "Write plain classes instead of dataclasses"
confidence: 0.7
evidence_count: 14
source_repo: tinydb
---
## Rule
Always write classes as plain class statements with a handwritten `__init__` where state is needed. Dataclasses, NamedTuple and Enum are never used.

## Example
```python
class Document(dict):
    def __init__(self, value: Mapping, doc_id: int):
        super().__init__(value)
        self.doc_id = doc_id
```

## Evidence
- tinydb/table.py:23
- tinydb/table.py:36
- tinydb/queries.py:72
- tinydb/storages.py:164
- tinydb/utils.py:43
- 14 of 14 classes
- Exceptions: none found in all tinydb/*.py files
