---
id: comments_docs-002
category: comments_docs
title: Give every class a one-line docstring
confidence: 0.7
evidence_count: 13
source_repo: project-a
---
## Rule
Give every class, including exceptions and dataclasses, a one-line docstring that says what it stands for and ends with a period. Do not list the fields.

## Example
```python
class Loan:
    """One copy of a book lent to a member."""
```

## Evidence
- models.py:9
- models.py:27
- models.py:46
- errors.py:9
- errors.py:25
- 13 of 13 classes
- Exceptions: none found in the 6 source modules
