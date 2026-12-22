---
id: formatting-005
category: formatting
title: "Leave out the trailing comma in multi-line calls"
confidence: 0.9
evidence_count: 18
source_repo: tinydb
---
## Rule
Never put a comma after the last argument of a call whose closing parenthesis is on its own line. This covers calls only, not list literals.

## Example
```python
super().__init__(
    test=_notest,
    hashval=(None,)
)
```

## Counter-example
```python
super().__init__(
    test=_notest,
    hashval=(None,),
)
```

## Evidence
- tinydb/queries.py:192
- tinydb/queries.py:433
- tinydb/queries.py:552
- tinydb/storages.py:109
- tinydb/table.py:401
- 18 of 18 multi-line calls with the closing parenthesis on its own line
- Exceptions: none found in all tinydb/*.py files
