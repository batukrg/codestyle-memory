---
id: naming-001
category: naming
title: Name functions in snake_case
confidence: 0.9
evidence_count: 22
source_repo: project-c
---
## Rule
Name functions in snake_case.

## Example
```python
def sum_by_category(expenses: list[Expense]) -> dict[str, int]:
```

## Evidence
- spending/budget.py:20
- spending/parsing.py:45
- spending/storage.py:28
- spending/summary.py:25
- 22 of 22 multi-word function names (the single-word name `main` fits any style)
- Exceptions: none found in all files of the scope
