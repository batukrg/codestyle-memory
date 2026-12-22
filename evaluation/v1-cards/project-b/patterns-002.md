---
id: patterns-002
category: patterns
title: Compare with None explicitly
confidence: 0.9
evidence_count: 19
source_repo: project-b
---
## Rule
Check the outcome of a call that may fail with `is not None` before using it. Do not rely on truthiness, because values such as 0 are valid results.

## Example
```python
fine = loans.returnBook(library, options.bookId, options.memberId, today)
# zero is a valid fine
if fine is not None:
```

## Counter-example
```python
if fine:
```

## Evidence
- cli.py:68
- cli.py:39
- fines.py:37
- loans.py:41
- loans.py:87
- 19 of 19 checks of a possibly missing result; 0 use truthiness
