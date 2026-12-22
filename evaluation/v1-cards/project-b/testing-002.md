---
id: testing-002
category: testing
title: Mirror each module with one test file and one test class
confidence: 0.9
evidence_count: 6
source_repo: project-b
---
## Rule
Create one test file per source module, named `tests/test<Module>.py` in camelCase, with a single class `Test<Module>`. For example, `loans.py` is tested by `TestLoans` in `tests/testLoans.py`. Name the test methods in camelCase too, as `test` plus the behaviour.

## Example
```python
class TestLoans(unittest.TestCase):
```

## Counter-example
```python
# tests/test_loans.py
class BorrowTests(unittest.TestCase):
```

## Evidence
- tests/testLoans.py:12
- tests/testBooks.py:9
- tests/testCli.py:10
- tests/testFines.py:11
- 6 of 6 modules; 20 of 20 test methods are camelCase
