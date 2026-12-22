---
id: error_handling-002
category: error_handling
title: Derive all exceptions from one project base class
confidence: 0.9
evidence_count: 7
source_repo: project-a
---
## Rule
Keep the exceptions in a module `errors.py`. Define one base class for the project and derive one small class per failure kind from it, with an `Error` suffix and only a docstring as body.

## Example
```python
class LibraryError(Exception):
    """Base class of every library error."""


class InvalidValueError(LibraryError):
    """A given value is empty, malformed or out of range."""
```

## Counter-example
```python
raise ValueError("Book not found")
```

## Evidence
- errors.py:8
- errors.py:12
- errors.py:16
- errors.py:24
- errors.py:32
- 7 of 7 specific exceptions derive from the base class at errors.py:4; all 14 raise statements use them
