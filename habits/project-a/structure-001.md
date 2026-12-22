---
id: structure-001
category: structure
title: Keep functions short
confidence: 0.9
evidence_count: 30
source_repo: project-a
---
## Rule
Keep every function under 30 lines including its docstring, and move separate steps into private helpers.

## Example
```python
def _get_active_loans(library: Library) -> tuple[Loan, ...]:
    return tuple(loan for loan in library.loans if loan.returned_on is None)
```

## Evidence
- catalog.py:9
- cli.py:48
- lending.py:16
- lending.py:133
- storage.py:28
- 30 of 30 source functions; average 12.9 lines, longest 27
- Exceptions: none found in the 6 source modules
