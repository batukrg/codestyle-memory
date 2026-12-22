---
id: comments_docs-006
category: comments_docs
title: "Document parameters with :param and no type fields"
confidence: 0.8
evidence_count: 46
source_repo: tinydb
---
## Rule
Describe parameters with reStructuredText `:param name:` fields and usually leave the types to the annotations instead of adding `:type` fields.

## Example
```python
:param storage: The storage instance to use for this table
:param name: The table name
```

## Counter-example
```python
:param access_mode: mode in which the file is opened (r, r+)
:type access_mode: str
```

## Evidence
- tinydb/table.py:69
- tinydb/table.py:70
- tinydb/queries.py:107
- tinydb/storages.py:20
- tinydb/database.py:123
- 46 of 47 documented parameters
- Exceptions: tinydb/storages.py:100
