---
id: patterns-005
category: patterns
title: Take the month as a slice of the ISO date
confidence: 0.6
evidence_count: 3
source_repo: project-c
---
## Rule
Represent a month as `YYYY-MM` text, taken from the ISO date with `isoformat()[:MONTH_LENGTH]`.

## Example
```python
month = expense.spent_on.isoformat()[:MONTH_LENGTH]
```

## Evidence
- spending/cli.py:41
- spending/parsing.py:42
- spending/summary.py:21
- 3 of 3 places that derive a month from a date
- Exceptions: none found in all files of the scope
