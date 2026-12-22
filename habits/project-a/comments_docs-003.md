---
id: comments_docs-003
category: comments_docs
title: Write Google-style docstrings for public functions
confidence: 0.9
evidence_count: 18
source_repo: project-a
---
## Rule
Give every public function a Google-style docstring: a one-line imperative summary, then `Args:`, `Returns:` and `Raises:` as far as they apply. Leave types out of the descriptions because the annotations carry them.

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
- catalog.py:40
- catalog.py:85
- cli.py:102
- lending.py:133
- storage.py:56
- 18 of 18 public functions
- Exceptions: none found in the 6 source modules
