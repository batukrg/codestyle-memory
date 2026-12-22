---
id: testing-004
category: testing
title: Annotate test functions
confidence: 0.9
evidence_count: 30
source_repo: project-c
---
## Rule
Give test functions, fixtures and test helpers type hints for all parameters and the return value, `-> None` for tests.

## Example
```python
def test_main__mentions_skipped_lines(files: CliFiles) -> None:
```

## Evidence
- tests/test_budget.py:22
- tests/test_cli.py:15
- tests/test_parsing.py:20
- tests/test_storage.py:12
- tests/test_summary.py:27
- 30 of 30 functions in test files
- Exceptions: none found in all files of the scope
