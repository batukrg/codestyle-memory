---
id: comments_docs-001
category: comments_docs
title: Document public functions in Google style, private ones not at all
confidence: 0.9
evidence_count: 30
source_repo: project-a
---
## Rule
Give every public function a docstring with a one-line imperative summary and Google-style `Args`, `Returns` and `Raises` sections, leaving out sections that do not apply. List errors raised by called functions too. Give private functions (leading underscore) no docstring.

## Example
```python
def get_book(library: Library, book_id: str) -> Book:
    """Find a book by its id.

    Args:
        library: Library to look in.
        book_id: Id of the book.

    Returns:
        The matching book.

    Raises:
        BookNotFoundError: If there is no such book.
    """
```

## Evidence
- catalog.py:85
- lending.py:113
- storage.py:36
- cli.py:102
- lending.py:20
- 30 of 30 functions: all 18 public ones have the docstring, all 12 private ones have none
