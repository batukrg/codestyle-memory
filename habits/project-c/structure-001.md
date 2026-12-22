---
id: structure-001
category: structure
title: Annotate all parameters and return values
confidence: 0.9
evidence_count: 54
source_repo: project-c
---
## Rule
Give every function parameter and every return value a type hint.

## Example
```python
def find_level(spent_cents: int, *, limit_cents: int) -> str | None:
```

## Evidence
- spending/budget.py:20
- spending/cli.py:86
- spending/parsing.py:14
- spending/storage.py:61
- spending/summary.py:34
- 54 of 54 parameters (31) and return values (23)
- Exceptions: none found in all files of the scope
