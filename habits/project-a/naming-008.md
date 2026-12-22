---
id: naming-008
category: naming
title: Prefix id fields with the entity name
confidence: 0.6
evidence_count: 4
source_repo: project-a
---
## Rule
Name the id of a record after its entity (`book_id`, `member_id`), also inside the record's own class. Do not call the field plain `id`.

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
- models.py:30
- 4 of 4 id fields
- Exceptions: none found in the 5 dataclasses
