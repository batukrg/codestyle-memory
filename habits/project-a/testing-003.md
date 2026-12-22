---
id: testing-003
category: testing
title: Give each test a one-line docstring stating the rule
confidence: 0.9
evidence_count: 19
source_repo: project-a
---
## Rule
Give every test a one-line docstring that states the tested rule as a full sentence with a period. Do not begin it with "Test that".

## Example
```python
"""The last copy cannot be lent twice."""
```

## Counter-example
```python
"""Test that borrowing fails."""
```

## Evidence
- tests/test_catalog.py:19
- tests/test_cli.py:36
- tests/test_lending.py:35
- tests/test_lending.py:53
- tests/test_storage.py:15
- 19 of 19 tests
- Exceptions: none found in the 4 test modules
