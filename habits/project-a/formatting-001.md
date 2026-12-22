---
id: formatting-001
category: formatting
title: Use lines of up to 100 characters
confidence: 0.9
evidence_count: 7
source_repo: project-a
---
## Rule
Keep signatures and expressions on one line up to 100 characters and wrap only beyond that. Do not wrap at 79 or 88.

## Example
```python
def return_book(library: Library, book_id: str, member_id: str, today: date) -> ReturnReceipt:
```

## Counter-example
```python
def return_book(
    library: Library, book_id: str, member_id: str, today: date
) -> ReturnReceipt:
```

## Evidence
- catalog.py:5
- cli.py:80
- lending.py:129
- lending.py:162
- 7 of 8 source lines longer than 88 characters stay within 100; cli.py:93 has 102
