---
id: patterns-001
category: patterns
title: Keep records in plain dictionaries
confidence: 0.6
evidence_count: 5
source_repo: project-b
---
## Rule
Represent records and the data store as plain dictionaries created with a literal. Never define a class, dataclass or named tuple for them; the source modules contain only functions.

## Example
```python
result = {'bookId': bookId, 'title': title, 'author': author, 'copies': copies}
```

## Counter-example
```python
@dataclass
class Book:
    bookId: str
```

## Evidence
- books.py:7
- loans.py:67
- members.py:6
- storage.py:7
- storage.py:17
- 5 of 5 places that create a record or the data store
- Exceptions: none found in all 6 source files
