---
id: formatting-006
category: formatting
title: "Leave out the trailing comma in multi-line signatures"
confidence: 0.5
evidence_count: 10
source_repo: tinydb
---
## Rule
Usually leave out the comma after the last parameter when a signature spans several lines.

## Example
```python
def contains(
    self,
    cond: Optional[QueryLike] = None,
    doc_id: Optional[int] = None
) -> bool:
```

## Evidence
- tinydb/table.py:410
- tinydb/table.py:95
- tinydb/table.py:340
- tinydb/queries.py:247
- 10 of 14 multi-line function signatures
- Exceptions: tinydb/table.py:320, tinydb/table.py:463, tinydb/table.py:569, tinydb/table.py:663
