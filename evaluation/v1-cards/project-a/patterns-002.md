---
id: patterns-002
category: patterns
title: Return updated copies instead of mutating state
confidence: 0.9
evidence_count: 5
source_repo: project-a
---
## Rule
Write state changes as functions that take the current object and return a new one built with `dataclasses.replace`, extending collections by tuple unpacking. Never modify an argument.

## Example
```python
    return replace(library, books=(*library.books, book))
```

## Counter-example
```python
    library.books.append(book)
```

## Evidence
- catalog.py:61
- catalog.py:82
- lending.py:159
- lending.py:178
- lending.py:180
- 5 of 5 record updates; no mutating call on a record or collection
