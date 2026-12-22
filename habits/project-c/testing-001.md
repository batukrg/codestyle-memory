---
id: testing-001
category: testing
title: Name tests test_function__behavior
confidence: 0.9
evidence_count: 28
source_repo: project-c
---
## Rule
Name a test `test_<function>__<behavior>`: the tested function, two underscores, then a phrase in the present tense that says what it does.

## Example
```python
def test_load_expenses__treats_missing_file_as_empty(tmp_path: Path) -> None:
```

## Counter-example
```python
def test_missing_file():
```

## Evidence
- tests/test_budget.py:30
- tests/test_cli.py:49
- tests/test_parsing.py:62
- tests/test_storage.py:12
- tests/test_summary.py:40
- 28 of 28 tests
- Exceptions: none found in all files of the scope
