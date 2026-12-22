---
id: naming-003
category: naming
title: "Name classes in PascalCase with uppercase acronyms"
confidence: 0.7
evidence_count: 14
source_repo: tinydb
---
## Rule
Always name classes in PascalCase and keep acronyms fully uppercase (JSONStorage, LRUCache).

## Example
```python
class JSONStorage(Storage):
```

## Evidence
- tinydb/storages.py:79
- tinydb/utils.py:43
- tinydb/middlewares.py:76
- tinydb/table.py:23
- 14 of 14 classes in the package
- Exceptions: none found in all tinydb/*.py files
