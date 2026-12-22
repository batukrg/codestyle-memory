---
id: testing-005
category: testing
title: Check errors with pytest.raises around one call
confidence: 0.7
evidence_count: 11
source_repo: project-a
---
## Rule
Check a failure with `pytest.raises` and the specific project exception, with only the failing call inside the block.

## Example
```python
with pytest.raises(DuplicateIdError):
    add_book(library, book)
```

## Counter-example
```python
with pytest.raises(Exception):
    library = Library()
    add_book(library, book)
```

## Evidence
- tests/test_catalog.py:20
- tests/test_lending.py:30
- tests/test_lending.py:73
- tests/test_storage.py:34
- tests/test_storage.py:40
- 11 of 11 `pytest.raises` blocks
- Exceptions: none found in the 4 test modules
