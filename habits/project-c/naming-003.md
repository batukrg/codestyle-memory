---
id: naming-003
category: naming
title: Name module constants in UPPER_CASE
confidence: 0.7
evidence_count: 12
source_repo: project-c
---
## Rule
Name module-level constants in UPPER_CASE with underscores.

## Example
```python
CENTS_PER_UNIT: Final = 100
MAX_AMOUNT_CENTS: Final = 100_000_000
MONTH_LENGTH: Final = 7
```

## Evidence
- spending/budget.py:13
- spending/models.py:6
- spending/parsing.py:9
- spending/storage.py:12
- spending/summary.py:8
- 12 of 12 module-level constants
- Exceptions: none found in all files of the scope
