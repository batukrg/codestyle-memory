---
id: formatting-001
category: formatting
title: "Use single quotes for strings"
confidence: 0.8
evidence_count: 100
source_repo: tinydb
---
## Rule
Write string literals in single quotes. Exception: text that contains an apostrophe, and strings nested inside an f-string.

## Example
```python
raise ValueError('Query has no path')
```

## Counter-example
```python
raise ValueError("Query has no path")
```

## Evidence
- tinydb/queries.py:263
- tinydb/database.py:80
- tinydb/storages.py:13
- tinydb/middlewares.py:99
- 100 of 102 string literals that are not triple-quoted
- Exceptions: tinydb/table.py:646, tinydb/database.py:106
