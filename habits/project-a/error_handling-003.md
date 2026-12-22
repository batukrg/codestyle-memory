---
id: error_handling-003
category: error_handling
title: Name the offending value in error messages
confidence: 0.9
evidence_count: 14
source_repo: project-a
---
## Rule
Write exception messages as an f-string that contains the offending value or field and states the problem as one short sentence without a final period.

## Example
```python
    raise BookNotFoundError(f"Book {book_id} does not exist")
```

## Counter-example
```python
    raise BookNotFoundError("Not found.")
```

## Evidence
- catalog.py:60
- catalog.py:101
- cli.py:28
- lending.py:24
- storage.py:73
- 14 of 14 raise statements
