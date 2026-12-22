---
id: structure-004
category: structure
title: Pass shared state explicitly as the first parameter
confidence: 0.9
evidence_count: 22
source_repo: project-b
---
## Rule
Pass the shared data object (`library`) into every function that needs it, always as the first parameter. Do not keep it in a module global.

## Example
```python
def findMember(library, memberId):
```

## Counter-example
```python
def findMember(memberId):
    global library
```

## Evidence
- members.py:15
- books.py:1
- loans.py:56
- fines.py:44
- storage.py:37
- 22 of 22 functions that use the library take it as first parameter
