---
id: testing-003
category: testing
title: Name test methods in camelCase after the behaviour
confidence: 0.9
evidence_count: 20
source_repo: project-b
---
## Rule
Name a test method in camelCase, starting with `test` and followed by the function or behaviour it checks, such as what is refused or reported. Never use snake_case.

## Example
```python
def testBorrowRefusesLateMember(self):
```

## Counter-example
```python
def test_borrow_refuses_late_member(self):
```

## Evidence
- tests/testLoans.py:42
- tests/testBooks.py:20
- tests/testFines.py:16
- tests/testStorage.py:23
- tests/testMembers.py:23
- 20 of 20 test methods
- Exceptions: none found in all 6 test files
