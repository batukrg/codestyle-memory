---
id: comments_docs-002
category: comments_docs
title: Put a comment inside every function
confidence: 0.9
evidence_count: 31
source_repo: project-b
---
## Rule
Put at least one comment inside every function, however short, on its own line directly above the step it explains. It states the purpose or the reason of the step.

## Example
```python
    # zero is a valid fine
    if fine is not None:
```

## Evidence
- cli.py:67
- cli.py:83
- storage.py:6
- books.py:20
- loans.py:58
- 31 of 31 functions in the source files
- Exceptions: none found in all 6 source files
