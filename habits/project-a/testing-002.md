---
id: testing-002
category: testing
title: Name tests after subject and expected behaviour
confidence: 0.9
evidence_count: 19
source_repo: project-a
---
## Rule
Name a test `test_<subject>_<expected behaviour>` as a readable phrase with a verb. For refused input use `rejects`, as in `test_add_book_rejects_duplicate_id`.

## Example
```python
def test_borrow_rejects_unavailable_book(lent_library: Library, today: date) -> None:
```

## Counter-example
```python
def test_borrow_2() -> None:
```

## Evidence
- tests/test_catalog.py:18
- tests/test_cli.py:33
- tests/test_lending.py:52
- tests/test_lending.py:71
- tests/test_storage.py:30
- 19 of 19 tests
- Exceptions: none found in the 4 test modules
