---
id: testing-002
category: testing
title: Name test files test<Module>.py in camelCase
confidence: 0.7
evidence_count: 6
source_repo: project-b
---
## Rule
Put the tests of a module into `tests/test<Module>.py`, written in camelCase (`testBooks.py`), never `test_books.py`. Each source module has its own test file.

## Example
```python
import books
```

## Evidence
- tests/testBooks.py:5
- tests/testCli.py:7
- tests/testFines.py:6
- tests/testLoans.py:7
- tests/testMembers.py:5
- 6 of 6 test files
- Exceptions: none found in all 6 test files
