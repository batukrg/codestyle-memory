---
id: testing-006
category: testing
title: "Write tests without docstrings"
confidence: 0.8
evidence_count: 167
source_repo: tinydb
---
## Rule
Let the test name describe the behaviour and usually leave out a docstring. Some regression tests have one that names the issue.

## Example
```python
def test_update_returns_ids(db: TinyDB):
    db.drop_tables()
```

## Evidence
- tests/test_tinydb.py:325
- tests/test_queries.py:80
- tests/test_utils.py:22
- tests/test_tables.py:52
- 167 of 179 tests
- Exceptions: tests/test_queries.py:191, tests/test_queries.py:254, tests/test_storages.py:53, tests/test_storages.py:83, tests/test_storages.py:215, tests/test_tables.py:234, tests/test_tinydb.py:655, tests/test_tinydb.py:695, tests/test_tinydb.py:725, tests/test_tinydb.py:742, tests/test_tinydb.py:877, tests/test_utils.py:119
