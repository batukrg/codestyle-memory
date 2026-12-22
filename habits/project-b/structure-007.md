---
id: structure-007
category: structure
title: Pass the current date as the last parameter today
confidence: 0.9
evidence_count: 15
source_repo: project-b
---
## Rule
Pass the current date as the last parameter, named `today`, to every function that needs it. Read the clock only for the default value of the command-line option.

## Example
```python
def countLateDays(loan, today):
```

## Counter-example
```python
def countLateDays(loan):
    today = datetime.date.today()
```

## Evidence
- fines.py:19
- loans.py:35
- loans.py:83
- cli.py:55
- fines.py:33
- 15 of 15 functions that use the current date
- Exceptions: none found in all 6 source files (`datetime.date.today` is called only at cli.py:25)
