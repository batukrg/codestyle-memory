---
id: error_handling-002
category: error_handling
title: Raise specific project exceptions
confidence: 0.7
evidence_count: 14
source_repo: project-a
---
## Rule
Report a failure by raising the specific project exception for it. Do not raise built-in exceptions such as `ValueError`, and do not return `None` or a flag to signal failure.

## Example
```python
raise BookNotFoundError(f"Book {book_id} does not exist")
```

## Counter-example
```python
raise ValueError("unknown book")
```

## Evidence
- catalog.py:58
- catalog.py:101
- cli.py:28
- lending.py:24
- storage.py:53
- 14 of 14 `raise` statements
- Exceptions: none found in the 6 source modules
