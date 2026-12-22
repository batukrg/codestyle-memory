---
id: naming-006
category: naming
title: Prefix module-internal functions with an underscore
confidence: 0.7
evidence_count: 12
source_repo: project-a
---
## Rule
Start the name of a function with one underscore when only its own module uses it. Functions that other modules or tests import have no underscore.

## Example
```python
def _require_text(value: str, label: str) -> None:
```

## Evidence
- catalog.py:9
- cli.py:22
- lending.py:16
- lending.py:20
- storage.py:19
- 12 of 12 functions that are used only inside their module
- Exceptions: none found in all 30 source functions and the imports of the tests
