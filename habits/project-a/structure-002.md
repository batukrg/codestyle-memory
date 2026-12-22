---
id: structure-002
category: structure
title: Pass the current date in as a parameter
confidence: 0.9
evidence_count: 9
source_repo: project-a
---
## Rule
Let functions that depend on the current date take it as a `today: date` parameter. Read the system clock only at the command line boundary.

## Example
```python
def is_overdue(loan: Loan, today: date) -> bool:
```

## Counter-example
```python
def is_overdue(loan: Loan) -> bool:
    return date.today() > loan.due_on
```

## Evidence
- lending.py:27
- lending.py:70
- lending.py:97
- lending.py:133
- cli.py:80
- 9 of 9 functions that need the current date; the only clock read is cli.py:24, where the date option is parsed
