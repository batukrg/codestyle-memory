---
id: patterns-005
category: patterns
title: Hold collections in tuples
confidence: 0.6
evidence_count: 13
source_repo: project-a
---
## Rule
Usually store, build and return collections of records as tuples. Exceptions: a local list that is only counted with `len`, and the `list[str]` of command line arguments.

## Example
```python
books: tuple[Book, ...] = ()
```

## Counter-example
```python
books: list[Book] = field(default_factory=list)
```

## Evidence
- lending.py:70
- lending.py:179
- models.py:39
- models.py:41
- storage.py:30
- 13 of 16 places that declare, build or extend a collection
- Exceptions: cli.py:102, lending.py:52, lending.py:93
