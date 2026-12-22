---
id: testing-008
category: testing
title: Test with real modules instead of mocks
confidence: 0.7
evidence_count: 6
source_repo: project-b
---
## Rule
Test against the real modules and build test data with the functions of the project. Never use mocks or patches.

## Example
```python
self.library = storage.createLibrary()
self.book = books.addBook(self.library, 'b1', 'Dune', 'Frank Herbert', 2)
```

## Evidence
- tests/testBooks.py:12
- tests/testCli.py:21
- tests/testFines.py:26
- tests/testLoans.py:18
- tests/testStorage.py:26
- 6 of 6 test files
- Exceptions: none found in all 6 test files
