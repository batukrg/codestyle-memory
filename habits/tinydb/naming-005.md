---
id: naming-005
category: naming
title: "Name TypeVars with one uppercase letter"
confidence: 0.6
evidence_count: 5
source_repo: tinydb
---
## Rule
Always name a TypeVar with a single uppercase letter at module level.

## Example
```python
K = TypeVar('K')
V = TypeVar('V')
```

## Evidence
- tinydb/utils.py:9
- tinydb/utils.py:10
- tinydb/utils.py:11
- tinydb/utils.py:12
- tinydb/mypy_plugin.py:8
- 5 of 5 TypeVars
- Exceptions: none found in all tinydb/*.py files
