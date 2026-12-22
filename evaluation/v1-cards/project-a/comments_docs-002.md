---
id: comments_docs-002
category: comments_docs
title: Start modules and classes with a one-line docstring
confidence: 0.9
evidence_count: 19
source_repo: project-a
---
## Rule
Give every module and class a docstring of exactly one short line that says what it contains or represents and ends with a period. Do not list attributes.

## Example
```python
class Loan:
    """One copy of a book lent to a member."""
```

## Counter-example
```python
class Loan:
    """Loan class.

    Attributes:
        book_id: Id of the book.
    """
```

## Evidence
- lending.py:1
- storage.py:1
- models.py:27
- errors.py:25
- 19 of 19 (6 modules, 13 classes)
