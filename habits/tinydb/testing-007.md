---
id: testing-007
category: testing
title: "Group related asserts in one test"
confidence: 0.8
evidence_count: 113
source_repo: tinydb
---
## Rule
Put several related asserts, such as matching and non-matching inputs, into one test function instead of using `pytest.mark.parametrize`, which appears only once.

## Example
```python
def test_lt():
    query = Query().value < 1
    assert query({'value': 0})
    assert not query({'value': 1})
    assert not query({'value': 2})
```

## Evidence
- tests/test_queries.py:80
- tests/test_queries.py:161
- tests/test_tinydb.py:637
- tests/test_utils.py:51
- 113 of 114 tests that have several asserts or are parametrized
- Exceptions: tests/test_queries.py:554
