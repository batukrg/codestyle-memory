---
id: dependencies-002
category: dependencies
title: Import own modules by absolute path
confidence: 0.7
evidence_count: 12
source_repo: project-c
---
## Rule
Import modules of the same package by their absolute path that starts with the package name, never with a leading dot.

## Example
```python
from spending.models import Expense, LoadReport
from spending.parsing import build_expense, normalize_category, parse_cents
from spending.summary import format_cents
```

## Counter-example
```python
from .models import Expense
```

## Evidence
- spending/budget.py:5
- spending/cli.py:9
- spending/parsing.py:7
- spending/storage.py:8
- spending/summary.py:5
- 12 of 12 imports of own modules
- Exceptions: none found in all files of the scope
