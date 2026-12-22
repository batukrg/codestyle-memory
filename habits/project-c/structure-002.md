---
id: structure-002
category: structure
title: Use built-in generics in type hints
confidence: 0.9
evidence_count: 32
source_repo: project-c
---
## Rule
Write collection types with the built-in classes: `list[...]`, `dict[...]`, `tuple[...]`. Do not import `List`, `Dict` or `Tuple` from `typing`.

## Example
```python
def sum_by_category(expenses: list[Expense]) -> dict[str, int]:
```

## Evidence
- spending/budget.py:32
- spending/models.py:22
- spending/storage.py:28
- spending/summary.py:16
- spending/summary.py:25
- 32 of 32 collection types in annotations
- Exceptions: none found in all files of the scope
