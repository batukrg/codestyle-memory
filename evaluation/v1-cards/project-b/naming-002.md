---
id: naming-002
category: naming
title: Name module-level constants in camelCase
confidence: 0.9
evidence_count: 6
source_repo: project-b
---
## Rule
Write module-level constants and lookup tables in camelCase at the top level of the module, like ordinary variables. Do not use UPPER_CASE.

## Example
```python
dailyFine = 2
maxFine = 50
```

## Counter-example
```python
DAILY_FINE = 2
MAX_FINE = 50
```

## Evidence
- fines.py:5
- fines.py:6
- loans.py:7
- loans.py:8
- cli.py:11
- 6 of 6 module-level assignments
