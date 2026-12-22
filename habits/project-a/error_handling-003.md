---
id: error_handling-003
category: error_handling
title: Phrase error messages as short f-string sentences
confidence: 0.7
evidence_count: 14
source_repo: project-a
---
## Rule
Pass the exception one f-string that names the affected object or value and states the problem as a short sentence without a final period.

## Example
```python
raise BorrowingDeniedError(f"{member.name} has an overdue book")
```

## Counter-example
```python
raise BorrowingDeniedError("Error: borrowing failed.")
```

## Evidence
- catalog.py:11
- catalog.py:81
- cli.py:35
- lending.py:155
- storage.py:73
- 14 of 14 `raise` statements
- Exceptions: none found in the 6 source modules
