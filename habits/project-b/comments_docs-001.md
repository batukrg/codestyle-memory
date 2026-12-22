---
id: comments_docs-001
category: comments_docs
title: Write no docstrings
confidence: 0.9
evidence_count: 31
source_repo: project-b
---
## Rule
Give functions and modules no docstring. Explain the code with a `#` comment inside the function.

## Example
```python
def countActiveLoans(library, memberId):
    result = 0
    # closed loans do not count
```

## Evidence
- loans.py:25
- books.py:1
- fines.py:9
- members.py:15
- 31 of 31 functions in the source files, and none of the 6 modules has one either
- Exceptions: none found in all 6 source files
