---
id: testing-005
category: testing
title: Write no docstrings or comments in tests
confidence: 0.9
evidence_count: 30
source_repo: project-c
---
## Rule
Leave docstrings and comments out of test code; the test name describes the behavior.

## Example
```python
def test_normalize_category__rejects_blank_name() -> None:
    assert normalize_category("  ") == (None, 'category is empty')
```

## Counter-example
```python
"""Check that a blank name is rejected"""
```

## Evidence
- tests/test_budget.py:39
- tests/test_cli.py:28
- tests/test_parsing.py:75
- tests/test_storage.py:43
- tests/test_summary.py:53
- 30 of 30 functions in test files
- Exceptions: none found in all files of the scope
