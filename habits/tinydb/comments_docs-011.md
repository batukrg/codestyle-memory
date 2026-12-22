---
id: comments_docs-011
category: comments_docs
title: "Start comments with a capital letter"
confidence: 0.8
evidence_count: 157
source_repo: tinydb
---
## Rule
Start a comment with a capital letter. Exceptions: comments that begin with a code name or continue an earlier one with `...`.

## Example
```python
# Prepare the cache
```

## Evidence
- tinydb/middlewares.py:92
- tinydb/storages.py:155
- tinydb/table.py:802
- tinydb/database.py:94
- 157 of 162 comment blocks
- Exceptions: tinydb/queries.py:127, tinydb/queries.py:242, tinydb/queries.py:567, tinydb/table.py:243, tinydb/table.py:442
