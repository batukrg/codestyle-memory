---
id: testing-003
category: testing
title: Keep one test file per module
confidence: 0.6
evidence_count: 5
source_repo: project-c
---
## Rule
Put the tests of `<module>.py` into `tests/test_<module>.py`.

## Example
```python
from spending.budget import check_budgets, find_level, render_alert
```

## Evidence
- tests/test_budget.py:3
- tests/test_cli.py:6
- tests/test_parsing.py:7
- tests/test_storage.py:6
- tests/test_summary.py:7
- 5 of 5 test files
- Exceptions: none found in all files of the scope
