---
id: structure-005
category: structure
title: Define constants directly below the imports
confidence: 0.5
evidence_count: 5
source_repo: project-b
---
## Rule
Define module-level constants directly below the imports, before the first function. Exception: a table that refers to functions of the module stands below those functions.

## Example
```python
import members

dailyFine = 2
maxFine = 50
```

## Evidence
- cli.py:11
- fines.py:5
- fines.py:6
- loans.py:7
- loans.py:8
- 5 of 6 module-level constants
- Exceptions: cli.py:94
