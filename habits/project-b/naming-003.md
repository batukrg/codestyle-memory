---
id: naming-003
category: naming
title: Name module constants in camelCase
confidence: 0.7
evidence_count: 6
source_repo: project-b
---
## Rule
Name module-level constants in camelCase like other variables, never in UPPER_CASE.

## Example
```python
dailyFine = 2
maxFine = 50
```

## Evidence
- fines.py:5
- fines.py:6
- loans.py:7
- loans.py:8
- cli.py:11
- 6 of 6 module-level constants
- Exceptions: none found in all 6 source files
