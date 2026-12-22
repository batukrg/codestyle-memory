---
id: testing-010
category: testing
title: Keep shared sample data in Final constants
confidence: 0.6
evidence_count: 3
source_repo: project-c
---
## Rule
Define sample records used by several tests as UPPER_CASE module constants annotated with `Final`.

## Example
```python
LUNCH: Final = Expense(date(2026, 1, 5), 'food', 1250, "lunch, with tea")
BUS: Final = Expense(date(2026, 1, 6), "travel", 305)
```

## Evidence
- tests/test_storage.py:8
- tests/test_storage.py:9
- tests/test_summary.py:15
- 3 of 3 shared sample values in test modules
- Exceptions: none found in all files of the scope
