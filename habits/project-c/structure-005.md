---
id: structure-005
category: structure
title: Allow one positional parameter, make the rest keyword-only
confidence: 0.7
evidence_count: 7
source_repo: project-c
---
## Rule
Give a function at most one positional parameter: put `*` after the first one, so that all others are passed by keyword.

## Example
```python
def summarize_month(expenses: list[Expense], *, month: str) -> MonthSummary:
```

## Counter-example
```python
def summarize_month(expenses: list[Expense], month: str) -> MonthSummary:
```

## Evidence
- spending/budget.py:20
- spending/budget.py:29
- spending/cli.py:15
- spending/parsing.py:53
- spending/storage.py:61
- 7 of 7 functions with two or more parameters
- Exceptions: none found in all files of the scope
