---
id: formatting-003
category: formatting
title: Leave no blank lines inside functions
confidence: 0.9
evidence_count: 23
source_repo: project-c
---
## Rule
Never put a blank line inside a function body, not even after the docstring.

## Example
```python
def sum_by_category(expenses: list[Expense]) -> dict[str, int]:
    """Add up the expenses of each category"""
    cents_by_category = {}
    for expense in expenses:
        previous_cents = cents_by_category.get(expense.category, 0)
        cents_by_category[expense.category] = previous_cents + expense.amount_cents
    return cents_by_category
```

## Evidence
- spending/cli.py:31
- spending/cli.py:65
- spending/parsing.py:53
- spending/storage.py:38
- spending/summary.py:34
- 23 of 23 functions
- Exceptions: none found in all files of the scope
