---
id: testing-001
category: testing
title: Test with unittest and its assert methods
confidence: 0.9
evidence_count: 6
source_repo: project-b
---
## Rule
Write tests with the standard `unittest` module: classes derived from `unittest.TestCase` and `self.assert...` methods. Do not use pytest or bare `assert`.

## Example
```python
class TestMembers(unittest.TestCase):
    def testFindMember(self):
        # known id first, then an unknown one
        self.assertEqual(members.findMember(self.library, 'm1'), self.member)
```

## Counter-example
```python
def test_find_member(library):
    assert findMember(library, 'm1')
```

## Evidence
- tests/testMembers.py:9
- tests/testBooks.py:9
- tests/testLoans.py:12
- tests/testStorage.py:11
- 6 of 6 test files; 0 bare `assert`
