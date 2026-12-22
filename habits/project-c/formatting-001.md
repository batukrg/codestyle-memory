---
id: formatting-001
category: formatting
title: Keep lines within 88 characters
confidence: 0.7
evidence_count: 6
source_repo: project-c
---
## Rule
Keep lines at 88 characters or shorter and split longer statements inside brackets, one element per line, without backslashes.

## Example
```python
def check_budgets(
    summary: MonthSummary,
    *,
    limit_cents_by_category: dict[str, int],
) -> list[BudgetAlert]:
```

## Evidence
- spending/cli.py:15
- spending/cli.py:33
- spending/storage.py:61
- spending/budget.py:29
- 6 of 6 source modules with code; the longest line has exactly 88 characters
- Exceptions: none found in all files of the scope
