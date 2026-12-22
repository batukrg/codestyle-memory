---
id: patterns-008
category: patterns
title: Pass the current date as a parameter
confidence: 0.7
evidence_count: 9
source_repo: project-a
---
## Rule
Give a function that depends on the current date a last parameter `today: date`. Call `date.today()` only where the command line options are parsed.

## Example
```python
def calculate_fine(loan: Loan, today: date) -> int:
```

## Counter-example
```python
def calculate_fine(loan: Loan) -> int:
    today = date.today()
```

## Evidence
- cli.py:48
- lending.py:27
- lending.py:70
- lending.py:97
- lending.py:133
- 9 of 9 functions that calculate with or pass on the current date
- Exceptions: none found in the 6 source modules; the only `date.today()` is the command line default in cli.py:24
