---
id: formatting-004
category: formatting
title: "Hang multi-line call arguments with the closing paren alone"
confidence: 0.8
evidence_count: 18
source_repo: tinydb
---
## Rule
When a call does not fit on one line, break after the opening parenthesis, indent the arguments by 4 spaces and put the closing parenthesis on its own line. Usually do not align arguments with the opening parenthesis.

## Example
```python
return self.document_class(
    doc,
    self.document_id_class(doc_id_)
)
```

## Evidence
- tinydb/table.py:401
- tinydb/queries.py:279
- tinydb/queries.py:318
- tinydb/storages.py:109
- tinydb/table.py:199
- 18 of 22 calls split over several lines
- Exceptions: tinydb/table.py:292, tinydb/table.py:167, tinydb/table.py:646, tinydb/queries.py:31
