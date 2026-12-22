---
id: patterns-006
category: patterns
title: Build collections with comprehensions
confidence: 0.7
evidence_count: 14
source_repo: project-a
---
## Rule
Filter and transform collections with a generator expression or comprehension, passed directly to `tuple`, `any`, `sum` or `join` where one fits. Do not fill a list with `append` in a loop.

## Example
```python
return any(book.book_id == book_id for book in library.books)
```

## Counter-example
```python
result = []
for loan in library.loans:
    if is_overdue(loan, today):
        result.append(loan)
```

## Evidence
- catalog.py:24
- lending.py:17
- lending.py:80
- lending.py:128
- storage.py:32
- 14 of 14 places that filter or transform a collection
- Exceptions: none found in the 6 source modules; the 5 `for` loops search for one record or register command line arguments
