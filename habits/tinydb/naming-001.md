---
id: naming-001
category: naming
title: "Name functions and methods in snake_case"
confidence: 0.9
evidence_count: 21
source_repo: tinydb
---
## Rule
Always name functions and methods in lowercase snake_case.

## Example
```python
def drop_tables(self) -> None:
```

## Evidence
- tinydb/database.py:163
- tinydb/table.py:180
- tinydb/queries.py:28
- tinydb/utils.py:21
- 21 of 21 multi-word function names in the package
- Exceptions: none found in all tinydb/*.py files
