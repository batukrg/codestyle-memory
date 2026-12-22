---
id: testing-007
category: testing
title: Use the specific unittest assertion methods
confidence: 0.9
evidence_count: 59
source_repo: project-b
---
## Rule
Check results with the matching `self.assert...` method (`assertEqual`, `assertIn`, `assertIsNone`, `assertTrue`), never with a plain `assert`. Check a refused action with `assertIsNone`.

## Example
```python
self.assertIsNone(fines.parseDate('soon'))
```

## Evidence
- tests/testFines.py:34
- tests/testBooks.py:17
- tests/testLoans.py:31
- tests/testLoans.py:46
- tests/testStorage.py:28
- 59 of 59 assertions
- Exceptions: none found in all 6 test files
