---
id: patterns-003
category: patterns
title: Model records as frozen dataclasses
confidence: 0.6
evidence_count: 5
source_repo: project-a
---
## Rule
Define a record as a `@dataclass(frozen=True)` with annotated fields and no methods. Do not use plain dictionaries, named tuples or mutable classes for records.

## Example
```python
@dataclass(frozen=True)
class Member:
    """A person who can borrow books."""

    member_id: str
    name: str
```

## Evidence
- models.py:7
- models.py:17
- models.py:25
- models.py:35
- models.py:44
- 5 of 5 record classes
- Exceptions: none found in the 6 source modules
