---
id: patterns-003
category: patterns
title: "Check types with isinstance"
confidence: 0.9
evidence_count: 20
source_repo: tinydb
---
## Rule
Always check types with `isinstance()`, preferring abstract types such as Mapping or Sequence for user input, never by comparing `type(x)`.

## Example
```python
if not isinstance(document, Mapping):
    raise ValueError('Document is not a Mapping')
```

## Evidence
- tinydb/table.py:149
- tinydb/queries.py:31
- tinydb/queries.py:122
- tinydb/utils.py:154
- tinydb/queries.py:529
- 20 of 20 type checks
- Exceptions: none found in all tinydb/*.py files
