---
id: structure-006
category: structure
title: Pass the data store as the first parameter library
confidence: 0.9
evidence_count: 22
source_repo: project-b
---
## Rule
Pass the data store to every function that needs it as the first parameter, named `library`. Never keep it in a global variable or an object.

## Example
```python
def borrowBook(library, bookId, memberId, today):
```

## Evidence
- books.py:18
- loans.py:56
- members.py:1
- fines.py:44
- storage.py:37
- 22 of 22 functions that work on the stored data
- Exceptions: none found in all 6 source files
