---
id: structure-001
category: structure
title: Put private helpers above the public functions
confidence: 0.9
evidence_count: 12
source_repo: project-a
---
## Rule
Give module-internal functions a leading underscore and define them at the top of the module, after imports and constants and before the first public function.

## Example
```python
def _get_active_loans(library: Library) -> tuple[Loan, ...]:
    return tuple(loan for loan in library.loans if loan.returned_on is None)
```

## Evidence
- catalog.py:9
- cli.py:22
- lending.py:16
- storage.py:13
- 12 of 12 private functions, in all 4 modules that contain functions
