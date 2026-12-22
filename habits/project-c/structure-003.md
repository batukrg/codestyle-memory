---
id: structure-003
category: structure
title: Declare constants with a bare Final
confidence: 0.7
evidence_count: 12
source_repo: project-c
---
## Rule
Annotate every module-level constant with `Final` from `typing`, without a type in brackets.

## Example
```python
EXPENSE_HEADER: Final = ['date', "category", 'amount', "note"]
BUDGET_HEADER: Final = ["category", 'limit']
ENCODING: Final = 'utf-8'
```

## Counter-example
```python
ENCODING = "utf-8"
```

## Evidence
- spending/budget.py:13
- spending/cli.py:59
- spending/models.py:6
- spending/parsing.py:9
- spending/summary.py:8
- 12 of 12 module-level constants
- Exceptions: none found in all files of the scope
