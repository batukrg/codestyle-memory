---
id: error_handling-002
category: error_handling
title: "End exception messages without a period"
confidence: 0.8
evidence_count: 18
source_repo: tinydb
---
## Rule
Write exception messages as a short capitalised or lowercase phrase without a final period. Exception: one message made of several sentences.

## Example
```python
raise RuntimeError('You have to pass either cond or doc_id')
```

## Evidence
- tinydb/table.py:432
- tinydb/middlewares.py:99
- tinydb/utils.py:134
- tinydb/queries.py:263
- tinydb/table.py:736
- 18 of 19 exceptions raised with a message
- Exceptions: tinydb/table.py:646
