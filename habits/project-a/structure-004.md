---
id: structure-004
category: structure
title: Take the state object as the first parameter
confidence: 0.9
evidence_count: 19
source_repo: project-a
---
## Rule
Write operations on the application state as module-level functions that take the state object (`library`) as their first parameter, not as methods of its class.

## Example
```python
def add_member(library: Library, member: Member) -> Library:
```

## Counter-example
```python
class Library:
    def add_member(self, member: Member) -> None:
```

## Evidence
- catalog.py:14
- catalog.py:64
- cli.py:48
- lending.py:42
- storage.py:56
- 19 of 19 functions that receive the library; the 5 dataclasses have no methods
- Exceptions: none found in the 6 source modules
