---
id: testing-004
category: testing
title: "Check errors with pytest.raises and the type only"
confidence: 0.8
evidence_count: 27
source_repo: tinydb
---
## Rule
Check expected errors with `with pytest.raises(<type>):` and usually leave out `match`. Add `match` when the message itself matters.

## Example
```python
with pytest.raises(RuntimeError):
    db.remove()
```

## Evidence
- tests/test_tinydb.py:269
- tests/test_queries.py:11
- tests/test_storages.py:154
- tests/test_utils.py:151
- tests/test_tables.py:206
- 27 of 33 uses of pytest.raises
- Exceptions: tests/test_middlewares.py:116, tests/test_middlewares.py:119, tests/test_queries.py:532, tests/test_tinydb.py:201, tests/test_tinydb.py:385, tests/test_tinydb.py:575
