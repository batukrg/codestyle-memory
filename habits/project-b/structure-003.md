---
id: structure-003
category: structure
title: Write module-level functions over plain dicts, not classes
confidence: 0.9
evidence_count: 31
source_repo: project-b
---
## Rule
Put behaviour in module-level functions and keep records as plain dicts and lists. Do not introduce classes, dataclasses or named tuples for application data.

## Example
```python
result = {'memberId': memberId, 'name': name}
library['members'][memberId] = result
```

## Counter-example
```python
@dataclass
class Member:
    memberId: str
    name: str
```

## Evidence
- members.py:6
- books.py:7
- loans.py:67
- storage.py:7
- 31 of 31 functions are module-level; 0 classes in the source files
