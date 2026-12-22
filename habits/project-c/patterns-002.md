---
id: patterns-002
category: patterns
title: Create records with positional arguments
confidence: 0.6
evidence_count: 5
source_repo: project-c
---
## Rule
Pass the field values of a record by position, in field order, not by keyword.

## Example
```python
return MonthSummary(month, total_cents, categories)
```

## Counter-example
```python
MonthSummary(month=month, total_cents=total_cents, categories=categories)
```

## Evidence
- spending/budget.py:43
- spending/parsing.py:70
- spending/storage.py:43
- spending/summary.py:40
- spending/summary.py:47
- 5 of 5 places that create a record
- Exceptions: none found in all files of the scope
