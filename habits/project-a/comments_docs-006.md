---
id: comments_docs-006
category: comments_docs
title: Begin docstrings of boolean functions with Tell whether
confidence: 0.6
evidence_count: 5
source_repo: project-a
---
## Rule
Begin the docstring summary of a function that returns `bool` with "Tell whether", and its `Returns:` text with "True if".

## Example
```python
def has_book(library: Library, book_id: str) -> bool:
    """Tell whether a book id is registered.

    Args:
        library: Library to look in.
        book_id: Id of the book.

    Returns:
        True if the book exists.
    """
```

## Evidence
- catalog.py:15
- catalog.py:28
- lending.py:28
- lending.py:43
- lending.py:57
- 5 of 5 functions that return `bool`
- Exceptions: none found in all 30 source functions
