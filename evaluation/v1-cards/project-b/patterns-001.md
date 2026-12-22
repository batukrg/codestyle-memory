---
id: patterns-001
category: patterns
title: Omit type hints
confidence: 0.9
evidence_count: 31
source_repo: project-b
---
## Rule
Write function signatures without parameter or return type annotations.

## Example
```python
def borrowBook(library, bookId, memberId, today):
```

## Counter-example
```python
def borrowBook(library: dict, bookId: str, memberId: str, today: date) -> dict | None:
```

## Evidence
- loans.py:56
- books.py:1
- fines.py:9
- storage.py:37
- 31 of 31 functions; 0 of 70 parameters are annotated
