---
id: testing-009
category: testing
title: "Write the expected literal on the right"
confidence: 0.8
evidence_count: 221
source_repo: tinydb
---
## Rule
Write equality asserts as `assert <actual> == <expected literal>`. Exception: one test puts the literal first.

## Example
```python
assert db.insert({'int': 1, 'char': 'a'}) == 1
```

## Evidence
- tests/test_tinydb.py:48
- tests/test_utils.py:19
- tests/test_tables.py:11
- tests/test_operations.py:12
- 221 of 225 equality asserts with a literal on exactly one side
- Exceptions: tests/test_tinydb.py:822, tests/test_tinydb.py:829, tests/test_tinydb.py:837, tests/test_tinydb.py:841
