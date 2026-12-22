---
id: patterns-001
category: patterns
title: Annotate every parameter and return value
confidence: 0.9
evidence_count: 57
source_repo: project-a
---
## Rule
Annotate every function parameter and every return type, also in private functions and with `-> None`.

## Example
```python
def save_library(library: Library, path: Path) -> None:
```

## Evidence
- catalog.py:9
- cli.py:80
- lending.py:20
- lending.py:133
- storage.py:56
- 57 of 57 parameters, 30 of 30 return types
- Exceptions: none found in the 6 source modules
