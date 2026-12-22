---
id: testing-004
category: testing
title: Prepare shared test data in setUp
confidence: 0.7
evidence_count: 6
source_repo: project-b
---
## Rule
Prepare the data that the tests of a class share in `setUp` and keep it in attributes of `self`.

## Example
```python
    def setUp(self):
        # one member
        self.library = storage.createLibrary()
        self.member = members.addMember(self.library, 'm1', 'Ada')
```

## Evidence
- tests/testMembers.py:10
- tests/testBooks.py:10
- tests/testCli.py:11
- tests/testLoans.py:13
- tests/testStorage.py:12
- 6 of 6 test classes
- Exceptions: none found in all 6 test files
