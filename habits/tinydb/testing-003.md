---
id: testing-003
category: testing
title: "Use the shared db fixture"
confidence: 0.8
evidence_count: 77
source_repo: tinydb
---
## Rule
Take the prepared database from the `db` fixture in conftest.py, which runs each test with memory and JSON storage. Exception: tests that need several databases, special data or an empty new one build it themselves.

## Example
```python
def test_remove_multiple(db: TinyDB):
    db.remove(where('int') == 1)

    assert len(db) == 0
```

## Evidence
- tests/test_tinydb.py:273
- tests/test_operations.py:5
- tests/test_tables.py:16
- tests/test_queries.py:560
- 77 of 87 tests that use the fixture or build their own memory database
- Exceptions: tests/test_queries.py:205, tests/test_storages.py:145, tests/test_tinydb.py:658, tests/test_tinydb.py:819, tests/test_tinydb.py:856, tests/test_tinydb.py:880, tests/test_tinydb.py:942, tests/test_tinydb.py:949, tests/test_tinydb.py:971, tests/test_tinydb.py:977
