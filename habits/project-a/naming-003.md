---
id: naming-003
category: naming
title: Name fixed numbers as UPPER_CASE module constants
confidence: 0.6
evidence_count: 4
source_repo: project-a
---
## Rule
Give the numeric limits of a business rule an UPPER_CASE name with full words and define them at the top of the module that uses them, directly below the imports. Comparisons with 0 and 1 stay inline.

## Example
```python
LOAN_DAYS = 14
MAX_ACTIVE_LOANS = 3
```

## Evidence
- lending.py:10
- lending.py:11
- lending.py:12
- lending.py:13
- 4 of 4 module-level constants
- Exceptions: none found in the 6 source modules
