---
id: testing-002
category: testing
title: Write tests as plain functions with assert
confidence: 0.9
evidence_count: 28
source_repo: project-c
---
## Rule
Write each test as a module-level pytest function that checks with a plain `assert`. Do not use test classes or `unittest` methods.

## Example
```python
def test_filter_month__ignores_other_months() -> None:
    assert filter_month(EXPENSES, month="2026-02") == EXPENSES[3:]
```

## Evidence
- tests/test_budget.py:39
- tests/test_cli.py:49
- tests/test_parsing.py:66
- tests/test_storage.py:25
- tests/test_summary.py:31
- 28 of 28 tests
- Exceptions: none found in all files of the scope
