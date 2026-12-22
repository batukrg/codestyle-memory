---
id: error_handling-001
category: error_handling
title: Derive all project exceptions from one base class
confidence: 0.7
evidence_count: 6
source_repo: project-a
---
## Rule
Define project exceptions in the errors module as direct subclasses of one project base exception. End each name with `Error` and give the class only a docstring as its body.

## Example
```python
class LibraryError(Exception):
    """Base class of every library error."""


class InvalidValueError(LibraryError):
    """A given value is empty, malformed or out of range."""
```

## Evidence
- errors.py:8
- errors.py:12
- errors.py:16
- errors.py:28
- errors.py:32
- 6 of 6 exceptions besides the base class
- Exceptions: none found in the 6 source modules
