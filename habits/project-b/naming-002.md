---
id: naming-002
category: naming
title: Name variables and parameters in camelCase
confidence: 0.9
evidence_count: 38
source_repo: project-b
---
## Rule
Name local variables and parameters in camelCase, never in snake_case.

## Example
```python
dueDate = parseDate(loan['dueOn'])
```

## Evidence
- fines.py:21
- books.py:49
- storage.py:40
- cli.py:75
- books.py:38
- 38 of 38 multi-word parameters and assigned local names
- Exceptions: none found in all 6 source files
