---
id: naming-007
category: naming
title: Start boolean functions with is_ or has_
confidence: 0.6
evidence_count: 5
source_repo: project-a
---
## Rule
Start the name of a function that returns `bool` with `is_` or `has_`.

## Example
```python
def is_overdue(loan: Loan, today: date) -> bool:
```

## Counter-example
```python
def check_overdue(loan: Loan, today: date) -> bool:
```

## Evidence
- catalog.py:14
- catalog.py:27
- lending.py:27
- lending.py:42
- lending.py:56
- 5 of 5 functions that return `bool`
- Exceptions: none found in all 30 source functions
