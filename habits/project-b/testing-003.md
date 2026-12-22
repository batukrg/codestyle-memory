---
id: testing-003
category: testing
title: Start each test with a comment that describes the case
confidence: 0.9
evidence_count: 19
source_repo: project-b
---
## Rule
Begin every test method with one short lowercase comment that states the scenario or the expected rule, instead of a docstring.

## Example
```python
def testBorrowRefusesFourthBook(self):
    # three books are allowed
    books.addBook(self.library, 'b2', 'Emma', 'Jane Austen', 4)
```

## Counter-example
```python
def testBorrowRefusesFourthBook(self):
    """A fourth book is refused."""
```

## Evidence
- tests/testLoans.py:34
- tests/testFines.py:24
- tests/testMembers.py:16
- tests/testCli.py:19
- 19 of 20 tests; tests/testStorage.py:31 has a statement before the comment
