---
id: testing-002
category: testing
title: "Keep one test file per module"
confidence: 0.5
evidence_count: 7
source_repo: tinydb
---
## Rule
Put the tests of a module into one file `tests/test_<module>.py`. The table and database modules use the variants test_tables.py and test_tinydb.py. The mypy plugin and the version file have none.

## Example
```python
from tinydb import where
from tinydb.operations import delete, increment, decrement, add, subtract, set
```

## Evidence
- tests/test_operations.py:2
- tests/test_queries.py:7
- tests/test_utils.py:3
- tests/test_storages.py:9
- tests/test_middlewares.py:6
- 7 of 9 modules besides __init__.py
- Exceptions: tinydb/mypy_plugin.py:1, tinydb/version.py:1
