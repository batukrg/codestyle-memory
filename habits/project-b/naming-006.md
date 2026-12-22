---
id: naming-006
category: naming
title: Start function names with a verb
confidence: 0.8
evidence_count: 30
source_repo: project-b
---
## Rule
Start a function name with a verb that says what it does (`add`, `find`, `count`, `parse`, `format`, `run`), followed by its object. Exception: the entry point `main`.

## Example
```python
def parseCopies(copiesText):
```

## Evidence
- books.py:18
- books.py:38
- fines.py:33
- loans.py:35
- members.py:1
- 30 of 31 functions in the source files
- Exceptions: cli.py:105
