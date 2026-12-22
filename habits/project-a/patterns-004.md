---
id: patterns-004
category: patterns
title: Return changed copies instead of mutating
confidence: 0.6
evidence_count: 5
source_repo: project-a
---
## Rule
Change a record by returning a new one made with `dataclasses.replace`, and extend its collections by unpacking into a new tuple. Never mutate the object that was passed in.

## Example
```python
return replace(library, books=(*library.books, book))
```

## Counter-example
```python
library.books.append(book)
return library
```

## Evidence
- catalog.py:61
- catalog.py:82
- lending.py:159
- lending.py:178
- lending.py:180
- 5 of 5 changes to a record
- Exceptions: none found in the 6 source modules
