---
id: comments_docs-009
category: comments_docs
title: "Mark code names with double backticks"
confidence: 0.8
evidence_count: 118
source_repo: tinydb
---
## Rule
Put code names in docstrings and comments in double backticks, usually not in single ones.

## Example
```python
# File is empty, so we return ``None`` so TinyDB can properly
# initialize the database
```

## Evidence
- tinydb/storages.py:132
- tinydb/table.py:148
- tinydb/queries.py:182
- tinydb/utils.py:155
- tinydb/database.py:172
- 118 of 130 backtick spans in docstrings and comments
- Exceptions: tinydb/queries.py:54, tinydb/storages.py:91, tinydb/table.py:154, tinydb/table.py:281, tinydb/table.py:282, tinydb/table.py:283, tinydb/table.py:290, tinydb/table.py:396, tinydb/table.py:397, tinydb/table.py:398, tinydb/utils.py:39
