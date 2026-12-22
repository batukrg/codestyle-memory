---
id: testing-001
category: testing
title: Write one unittest class per module
confidence: 0.7
evidence_count: 6
source_repo: project-b
---
## Rule
Write tests with `unittest`, one class `Test<Module>(unittest.TestCase)` per tested module. Never use `pytest` or test functions outside a class.

## Example
```python
class TestBooks(unittest.TestCase):
```

## Evidence
- tests/testBooks.py:9
- tests/testCli.py:10
- tests/testFines.py:11
- tests/testLoans.py:12
- tests/testStorage.py:11
- 6 of 6 test files
- Exceptions: none found in all 6 test files
