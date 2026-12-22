---
id: comments_docs-001
category: comments_docs
title: Write no docstrings, use a short comment inside the function
confidence: 0.9
evidence_count: 31
source_repo: project-b
---
## Rule
Do not write docstrings for modules or functions. Put at least one short `#` comment inside each function body, directly above the main block, that gives the reason or the meaning of the step.

## Example
```python
def countAvailable(library, book):
    result = book['copies']
    # every open loan takes one copy from the shelf
    for loan in library['loans']:
```

## Counter-example
```python
def countAvailable(library, book):
    """Return the number of available copies."""
```

## Evidence
- books.py:30
- fines.py:23
- loans.py:13
- storage.py:13
- cli.py:67
- 31 of 31 functions contain a comment; 0 docstrings
