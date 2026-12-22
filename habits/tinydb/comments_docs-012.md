---
id: comments_docs-012
category: comments_docs
title: "End one-line comments without a period"
confidence: 0.8
evidence_count: 92
source_repo: tinydb
---
## Rule
Leave the final period off comments that fit on one line, usually even when they are full sentences.

## Example
```python
# Check if we need to flush the cache
```

## Evidence
- tinydb/middlewares.py:116
- tinydb/table.py:743
- tinydb/database.py:201
- tinydb/storages.py:119
- 92 of 96 one-line comments
- Exceptions: tinydb/queries.py:239, tinydb/queries.py:530, tinydb/queries.py:564, tinydb/table.py:442
