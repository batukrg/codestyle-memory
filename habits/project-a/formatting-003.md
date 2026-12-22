---
id: formatting-003
category: formatting
title: Keep lines within 100 characters
confidence: 0.8
evidence_count: 579
source_repo: project-a
---
## Rule
Usually keep lines within 100 characters. Use the width: do not wrap a signature or call that fits into 100 characters.

## Example
```python
def return_book(library: Library, book_id: str, member_id: str, today: date) -> ReturnReceipt:
```

## Evidence
- catalog.py:5
- cli.py:80
- cli.py:114
- lending.py:129
- lending.py:162
- 579 of 580 source lines, 7 of them longer than 88 characters
- Exceptions: cli.py:93 (102 characters)
