---
id: comments_docs-007
category: comments_docs
title: "Describe return values with :returns:"
confidence: 0.5
evidence_count: 11
source_repo: tinydb
---
## Rule
Describe return values with a `:returns:` field, usually not with `:return:`.

## Example
```python
:param document: the document to insert
:returns: the inserted document's ID
```

## Evidence
- tinydb/table.py:145
- tinydb/table.py:185
- tinydb/table.py:240
- tinydb/table.py:261
- tinydb/database.py:139
- 11 of 15 return fields in docstrings
- Exceptions: tinydb/database.py:209, tinydb/database.py:240, tinydb/queries.py:108, tinydb/queries.py:260
