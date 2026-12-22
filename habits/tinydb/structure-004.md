---
id: structure-004
category: structure
title: "Use built-in generics in annotations"
confidence: 0.9
evidence_count: 40
source_repo: tinydb
---
## Rule
Always annotate collections with built-in generics such as `dict[...]` and `list[...]`, never with `typing.Dict` or `typing.List`.

## Example
```python
self._tables: dict[str, Table] = {}
```

## Counter-example
```python
self._tables: Dict[str, Table] = {}
```

## Evidence
- tinydb/database.py:98
- tinydb/table.py:180
- tinydb/storages.py:48
- tinydb/queries.py:189
- tinydb/database.py:135
- 40 of 40 subscripted collection annotations
- Exceptions: none found in all tinydb/*.py files
