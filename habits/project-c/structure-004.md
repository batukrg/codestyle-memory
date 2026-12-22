---
id: structure-004
category: structure
title: Place constants between imports and definitions
confidence: 0.6
evidence_count: 11
source_repo: project-c
---
## Rule
Define module constants directly after the imports, before the first class or function. Exception: a constant that refers to functions of the module stands after them.

## Example
```python
from spending.models import CategoryTotal, Expense, MonthSummary
from spending.parsing import CENTS_PER_UNIT, MONTH_LENGTH

FULL_PERCENT: Final = 100


def format_cents(amount_cents: int) -> str:
```

## Evidence
- spending/budget.py:13
- spending/models.py:6
- spending/parsing.py:9
- spending/storage.py:12
- spending/summary.py:8
- 11 of 12 module-level constants
- Exceptions: spending/cli.py:59
