---
id: structure-003
category: structure
title: Start functions that can fail with result = None
confidence: 0.9
evidence_count: 21
source_repo: project-b
---
## Rule
In a function that can fail, write `result = None` as the first statement and assign the real value only on the path that succeeds.

## Example
```python
def findMember(library, memberId):
    result = None
```

## Evidence
- books.py:2
- cli.py:36
- fines.py:10
- members.py:16
- storage.py:12
- 21 of 21 functions that can return None
- Exceptions: none found in all 6 source files
