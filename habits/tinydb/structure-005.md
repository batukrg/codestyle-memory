---
id: structure-005
category: structure
title: "Write Optional and Union instead of the | operator"
confidence: 0.9
evidence_count: 43
source_repo: tinydb
---
## Rule
Always write optional and alternative types as `Optional[X]` and `Union[X, Y]`, never as `X | None` or `X | Y`.

## Example
```python
doc_id: Optional[Union[int, str]] = None,
```

## Counter-example
```python
doc_id: int | str | None = None,
```

## Evidence
- tinydb/table.py:343
- tinydb/queries.py:89
- tinydb/operations.py:26
- tinydb/utils.py:96
- tinydb/storages.py:48
- 43 of 43 Optional and Union annotations
- Exceptions: none found in all tinydb/*.py files
