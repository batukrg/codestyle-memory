---
id: naming-002
category: naming
title: "Name variables in snake_case"
confidence: 0.8
evidence_count: 35
source_repo: tinydb
---
## Rule
Name variables in lowercase snake_case. Exception: a module-level alias for a class is PascalCase like the class.

## Example
```python
updated_docs = self.update(document, cond, doc_ids)
```

## Evidence
- tinydb/table.py:653
- tinydb/table.py:266
- tinydb/storages.py:24
- tinydb/table.py:810
- 35 of 37 multi-word, non-constant variable names
- Exceptions: tinydb/database.py:14, tinydb/mypy_plugin.py:10
