---
id: patterns-005
category: patterns
title: Name business limits as module constants
confidence: 0.8
evidence_count: 4
source_repo: project-a
---
## Rule
Define business numbers as UPPER_CASE constants directly below the imports, with the unit or meaning in the name, and use them in code and tests instead of literals.

## Example
```python
LOAN_DAYS = 14
MAX_ACTIVE_LOANS = 3
DAILY_FINE = 2
MAX_FINE = 50
```

## Counter-example
```python
    return min(days_late * 2, 50)
```

## Evidence
- lending.py:10
- lending.py:11
- lending.py:12
- lending.py:13
- 4 of 5 configurable values; the default file name at cli.py:61 is an inline literal
