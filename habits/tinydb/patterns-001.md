---
id: patterns-001
category: patterns
title: "Build strings with f-strings or format()"
confidence: 0.9
evidence_count: 15
source_repo: tinydb
---
## Rule
Build strings with f-strings or `str.format()`; both are about equally common. Never use % formatting.

## Example
```python
'total={}'.format(len(self)),
```

## Counter-example
```python
'total=%d' % len(self)
```

## Evidence
- tinydb/table.py:120
- tinydb/database.py:103
- tinydb/table.py:167
- tinydb/queries.py:119
- tinydb/storages.py:153
- 15 of 15 formatted strings
- Exceptions: none found in all tinydb/*.py files
