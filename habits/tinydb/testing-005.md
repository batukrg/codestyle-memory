---
id: testing-005
category: testing
title: "Create test files below tmpdir"
confidence: 0.8
evidence_count: 21
source_repo: tinydb
---
## Rule
For tests that need a file, take the `tmpdir` fixture and build the path with `str(tmpdir.join(...))`. Exception: a few tests use `tmp_path` or tempfile.

## Example
```python
path = str(tmpdir.join('test.db'))
```

## Evidence
- tests/test_storages.py:22
- tests/test_middlewares.py:91
- tests/test_tinydb.py:698
- tests/test_tables.py:240
- 21 of 25 tests and fixtures that create files
- Exceptions: tests/conftest.py:13, tests/test_storages.py:101, tests/test_tinydb.py:158, tests/test_tinydb.py:175
