---
id: structure-002
category: structure
title: Define private helpers above the public functions
confidence: 0.6
evidence_count: 4
source_repo: project-a
---
## Rule
In a module, define the private helper functions first and all public functions after them.

## Example
```python
def _find_active_loan(library: Library, book_id: str, member_id: str) -> Loan:
    ...


def is_overdue(loan: Loan, today: date) -> bool:
    ...
```

## Evidence
- catalog.py:9
- cli.py:22
- lending.py:16
- storage.py:13
- 4 of 4 modules that have private functions
- Exceptions: none found in the 6 source modules
