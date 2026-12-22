---
id: error_handling-004
category: error_handling
title: Translate low-level exceptions with raise from
confidence: 0.6
evidence_count: 4
source_repo: project-a
---
## Rule
Where a built-in exception can occur, catch it in the same function and raise a project exception with `from error`, so that callers see only project exceptions and the cause is kept.

## Example
```python
try:
    return int(text)
except ValueError as error:
    raise InvalidValueError(f"{text} is not a valid number of copies") from error
```

## Evidence
- cli.py:28
- cli.py:35
- storage.py:53
- storage.py:73
- 4 of 4 handlers of built-in exceptions
- Exceptions: none found in the 6 source modules
