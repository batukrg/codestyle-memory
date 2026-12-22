---
id: testing-005
category: testing
title: Open each test with a comment about the case
confidence: 0.8
evidence_count: 25
source_repo: project-b
---
## Rule
Usually begin a test method and `setUp` with a one-line lowercase comment that describes the case. Use no docstring for it.

## Example
```python
    def testFineGrowsUpToMaximum(self):
        # early, in time, late and very late
```

## Evidence
- tests/testFines.py:17
- tests/testBooks.py:21
- tests/testCli.py:19
- tests/testLoans.py:28
- tests/testMembers.py:11
- 25 of 26 test methods and `setUp` methods
- Exceptions: tests/testStorage.py:31 (the comment follows the first statement)
