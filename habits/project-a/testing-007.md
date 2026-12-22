---
id: testing-007
category: testing
title: Annotate tests and fixtures completely
confidence: 0.9
evidence_count: 25
source_repo: project-a
---
## Rule
Annotate every parameter and the return type of tests and fixtures, with `-> None` for tests.

## Example
```python
def test_get_rejects_unknown_id(library: Library) -> None:
```

## Counter-example
```python
def test_get_rejects_unknown_id(library):
```

## Evidence
- conftest.py:43
- tests/test_catalog.py:47
- tests/test_cli.py:10
- tests/test_lending.py:44
- tests/test_storage.py:38
- 25 of 25 test functions and fixtures, 46 of 46 parameters
- Exceptions: none found in conftest.py and the 4 test modules
