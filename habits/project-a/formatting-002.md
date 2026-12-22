---
id: formatting-002
category: formatting
title: Format text with f-strings
confidence: 0.9
evidence_count: 23
source_repo: project-a
---
## Rule
Insert values into text with f-strings. Do not use `%` formatting or `str.format()`.

## Example
```python
raise DuplicateIdError(f"Book {book.book_id} already exists")
```

## Counter-example
```python
raise DuplicateIdError("Book {} already exists".format(book.book_id))
```

## Evidence
- catalog.py:60
- cli.py:42
- cli.py:96
- lending.py:153
- storage.py:67
- 23 of 23 formatted strings
- Exceptions: none found in the 6 source modules
