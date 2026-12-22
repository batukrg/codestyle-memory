---
id: structure-001
category: structure
title: Write no type hints
confidence: 0.9
evidence_count: 31
source_repo: project-b
---
## Rule
Write functions without type hints, both for parameters and for the return value.

## Example
```python
def addMember(library, memberId, name):
```

## Evidence
- members.py:1
- books.py:1
- fines.py:19
- storage.py:27
- 31 of 31 functions in the source files
- Exceptions: none found in all 6 source files
