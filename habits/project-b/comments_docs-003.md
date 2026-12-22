---
id: comments_docs-003
category: comments_docs
title: Write comments as one lowercase line without a period
confidence: 0.9
evidence_count: 37
source_repo: project-b
---
## Rule
Write a comment as a single short English line of its own that starts with a lowercase letter and has no period at the end. Never put it behind code on the same line.

## Example
```python
# a damaged file must not be mistaken for an empty library
```

## Counter-example
```python
# A damaged file must not be mistaken for an empty library.
```

## Evidence
- storage.py:13
- fines.py:23
- loans.py:49
- cli.py:27
- books.py:30
- 37 of 37 comments in the source files
- Exceptions: none found in all 6 source files
