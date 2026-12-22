---
id: patterns-001
category: patterns
title: Model records as NamedTuple classes
confidence: 0.6
evidence_count: 5
source_repo: project-c
---
## Rule
Define a record as a class based on `typing.NamedTuple`. Do not use dataclasses or plain dictionaries for records.

## Example
```python
class CategoryTotal(NamedTuple):
    """Hold the share of one category in a month"""

    category: str
    total_cents: int
    share_percent: int
```

## Counter-example
```python
@dataclass
class CategoryTotal:
```

## Evidence
- spending/models.py:10
- spending/models.py:19
- spending/models.py:26
- spending/models.py:34
- spending/models.py:42
- 5 of 5 record types
- Exceptions: none found in all files of the scope
