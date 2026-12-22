---
id: testing-009
category: testing
title: Pass fixed dates in tests
confidence: 0.7
evidence_count: 9
source_repo: project-b
---
## Rule
Create dates in tests as fixed values with `datetime.date(year, month, day)` and pass them to the tested function. Never call `date.today()` in a test or patch the clock. Command-line tests give the date as `--date=2026-03-01` when the result depends on it.

## Example
```python
self.today = datetime.date(2026, 3, 1)
```

## Evidence
- tests/testLoans.py:15
- tests/testLoans.py:44
- tests/testFines.py:18
- tests/testFines.py:29
- tests/testLoans.py:54
- 9 of 9 dates created in tests
- Exceptions: none found in all 6 test files
