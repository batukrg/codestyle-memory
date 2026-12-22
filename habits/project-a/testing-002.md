---
id: testing-002
category: testing
title: Name failure tests <action>_rejects_<case>
confidence: 0.9
evidence_count: 10
source_repo: project-a
---
## Rule
Name tests that expect an exception `test_<action>_rejects_<case>` and assert the specific project exception with `pytest.raises`. Add `match` when the same exception type has several causes.

## Example
```python
def test_borrow_rejects_unavailable_book(lent_library: Library, today: date) -> None:
    """The last copy cannot be lent twice."""
    with pytest.raises(BorrowingDeniedError, match="No copy"):
        borrow_book(lent_library, "b1", "m2", today)
```

## Counter-example
```python
def test_borrow_error(lent_library, today):
    with pytest.raises(Exception):
        borrow_book(lent_library, "b1", "m2", today)
```

## Evidence
- tests/test_catalog.py:18
- tests/test_catalog.py:47
- tests/test_lending.py:28
- tests/test_storage.py:30
- tests/test_storage.py:38
- 10 of 10 tests that use pytest.raises; `match` is used for all 3 checks of BorrowingDeniedError
