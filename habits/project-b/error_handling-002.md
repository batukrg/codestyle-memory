---
id: error_handling-002
category: error_handling
title: Compare with None explicitly
confidence: 0.9
evidence_count: 27
source_repo: project-b
---
## Rule
Check for a missing value with `is None` or `is not None`, never by truthiness, because 0 is a valid result. A function that gets `None` from another function returns `None` without a second message.

## Example
```python
    if fine is not None:
```

## Counter-example
```python
    if fine:
```

## Evidence
- cli.py:68
- cli.py:59
- fines.py:37
- loans.py:87
- loans.py:16
- 27 of 27 checks for a missing value
- Exceptions: none found in all 6 source files (books.py:57 and loans.py:101 test a list for being empty, not for None)
