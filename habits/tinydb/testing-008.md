---
id: testing-008
category: testing
title: "Define test doubles as local classes"
confidence: 0.7
evidence_count: 13
source_repo: tinydb
---
## Rule
Write stand-ins for storages, documents and middlewares as small classes inside the test function that needs them. Mock libraries are never used.

## Example
```python
class ReadOnlyMiddleware(Middleware):
    def write(self, data):
        raise AssertionError('No write for unchanged db')
```

## Evidence
- tests/test_tinydb.py:847
- tests/test_storages.py:162
- tests/test_storages.py:196
- tests/test_tinydb.py:207
- tests/test_queries.py:502
- 13 of 13 classes defined in tests
- Exceptions: none found in all tests/*.py files
