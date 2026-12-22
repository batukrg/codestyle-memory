---
id: comments_docs-005
category: comments_docs
title: "End docstring summaries with a period"
confidence: 0.8
evidence_count: 86
source_repo: tinydb
---
## Rule
End the summary sentence of a docstring with a period. Exceptions: summaries that end in a smiley, bold warning or colon, and one alias.

## Example
```python
"""
Truncate the table by removing all documents.
"""
```

## Evidence
- tinydb/table.py:739
- tinydb/storages.py:80
- tinydb/queries.py:73
- tinydb/database.py:215
- 86 of 91 docstrings
- Exceptions: tinydb/__init__.py:2, tinydb/database.py:164, tinydb/database.py:177, tinydb/queries.py:574, tinydb/utils.py:22
