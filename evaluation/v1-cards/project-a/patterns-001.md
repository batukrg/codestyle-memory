---
id: patterns-001
category: patterns
title: Model records as frozen dataclasses
confidence: 0.9
evidence_count: 5
source_repo: project-a
---
## Rule
Define every record as `@dataclass(frozen=True)` with typed fields, and type its collections as tuples (`tuple[Loan, ...]`) so that instances are immutable.

## Example
```python
@dataclass(frozen=True)
class Library:
    """Everything the library knows at one moment."""

    books: tuple[Book, ...] = ()
```

## Counter-example
```python
@dataclass
class Library:
    books: list[Book] = field(default_factory=list)
```

## Evidence
- models.py:7
- models.py:17
- models.py:25
- models.py:35
- models.py:44
- 5 of 5 record classes; all 3 collection fields are tuples
