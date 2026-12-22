---
id: formatting-002
category: formatting
title: End one-element-per-line constructs with a trailing comma
confidence: 0.6
evidence_count: 12
source_repo: project-c
---
## Rule
Put a comma after the last element when a call, signature, collection or import has one element per line. Exception: a call whose only argument is a nested call on its own line.

## Example
```python
expense, error = build_expense(
    row[0],
    category_text=row[1],
    amount_text=row[2],
    note=row[3],
)
```

## Evidence
- spending/budget.py:5
- spending/budget.py:29
- spending/cli.py:33
- spending/storage.py:30
- spending/summary.py:55
- 12 of 14 constructs split over several lines (comprehensions not counted)
- Exceptions: spending/budget.py:42, spending/summary.py:54
