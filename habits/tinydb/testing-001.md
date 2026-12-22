---
id: testing-001
category: testing
title: "Write tests as plain pytest functions"
confidence: 0.9
evidence_count: 179
source_repo: tinydb
---
## Rule
Always write tests as module-level `test_<behaviour>` functions in snake_case with bare `assert`, never as methods of a test class.

## Example
```python
def test_contains(db: TinyDB):
    assert db.contains(where('int') == 1)
    assert not db.contains(where('int') == 0)
```

## Evidence
- tests/test_tinydb.py:632
- tests/test_queries.py:55
- tests/test_storages.py:20
- tests/test_utils.py:6
- tests/test_tables.py:8
- 179 of 179 tests
- Exceptions: none found in all tests/*.py files
