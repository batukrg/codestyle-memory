---
id: comments_docs-003
category: comments_docs
title: Write no inline comments
confidence: 0.9
evidence_count: 6
source_repo: project-a
---
## Rule
Do not add `#` comments. Express intent through names, small helper functions and docstrings.

## Example
```python
    days_late = ((loan.returned_on or today) - loan.due_on).days
    if days_late <= 0:
        return 0
    return min(days_late * DAILY_FINE, MAX_FINE)
```

## Counter-example
```python
    # no fine if the loan is not late
    if days_late <= 0:
        return 0
```

## Evidence
- lending.py:107
- storage.py:67
- cli.py:64
- catalog.py:57
- 6 of 6 source files contain no `#` comment; the lines above are places where one could be expected
