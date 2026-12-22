---
id: testing-001
category: testing
title: Write tests as plain pytest functions
confidence: 0.9
evidence_count: 19
source_repo: project-a
---
## Rule
Write tests with pytest as module-level functions that use plain `assert`. Do not use test classes or `unittest`.

## Example
```python
def test_borrow_takes_copy_from_shelf(lent_library: Library, book: Book) -> None:
    """A lent copy is not available."""
    assert count_available(lent_library, book) == 0
```

## Evidence
- tests/test_catalog.py:10
- tests/test_cli.py:10
- tests/test_lending.py:23
- tests/test_storage.py:14
- 19 of 19 tests
- Exceptions: none found in the 4 test modules
