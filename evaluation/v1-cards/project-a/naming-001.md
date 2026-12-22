---
id: naming-001
category: naming
title: Prefix boolean functions with is_ or has_
confidence: 0.9
evidence_count: 5
source_repo: project-a
---
## Rule
Name every function that returns `bool` as a yes/no statement starting with `is_` or `has_`, and start its docstring with "Tell whether".

## Example
```python
def has_member(library: Library, member_id: str) -> bool:
    """Tell whether a member id is registered.
```

## Counter-example
```python
def check_member(library: Library, member_id: str) -> bool:
    """Checks the member."""
```

## Evidence
- catalog.py:14
- catalog.py:27
- lending.py:27
- lending.py:42
- lending.py:56
- 5 of 5 functions that return bool
