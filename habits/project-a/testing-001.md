---
id: testing-001
category: testing
title: Describe every test in a one-line docstring
confidence: 0.9
evidence_count: 19
source_repo: project-a
---
## Rule
Give each test function a one-line docstring that states the tested rule in domain language, as a full sentence, instead of repeating the function name.

## Example
```python
def test_borrow_rejects_late_member(lent_library: Library, today: date) -> None:
    """A late member has to return the book first."""
```

## Counter-example
```python
def test_borrow_rejects_late_member(lent_library, today):
    """Test borrow_book with a late member."""
```

## Evidence
- tests/test_catalog.py:19
- tests/test_lending.py:45
- tests/test_storage.py:15
- tests/test_cli.py:36
- 19 of 19 tests
