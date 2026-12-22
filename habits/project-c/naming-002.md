---
id: naming-002
category: naming
title: Name variables and parameters in snake_case
confidence: 0.9
evidence_count: 24
source_repo: project-c
---
## Rule
Name variables in snake_case. Module constants follow their own rule (UPPER_CASE).

## Example
```python
previous_cents = cents_by_category.get(expense.category, 0)
cents_by_category[expense.category] = previous_cents + expense.amount_cents
```

## Evidence
- spending/summary.py:29
- spending/storage.py:44
- spending/parsing.py:39
- spending/cli.py:20
- 24 of 24 multi-word variable names that are not constants
- Exceptions: none found in all files of the scope
