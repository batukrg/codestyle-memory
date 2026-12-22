---
id: naming-002
category: naming
title: Qualify ids with the entity name
confidence: 0.9
evidence_count: 17
source_repo: project-a
---
## Rule
Name identifiers `<entity>_id` everywhere, also inside the entity's own class. Do not use a bare `id`.

## Example
```python
class Book:
    """A title and the number of copies the library owns."""

    book_id: str
```

## Counter-example
```python
class Book:
    id: str
```

## Evidence
- models.py:11
- models.py:21
- models.py:29
- catalog.py:85
- lending.py:133
- 17 of 17 id fields and parameters (4 dataclass fields, 13 function parameters); no bare `id`
