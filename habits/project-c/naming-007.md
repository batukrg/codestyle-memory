---
id: naming-007
category: naming
title: Name dictionaries value_by_key
confidence: 0.7
evidence_count: 7
source_repo: project-c
---
## Rule
Name a dictionary after its values and its keys, joined by `by`: `cents_by_category`, `HANDLER_BY_COMMAND`. This holds for constants, parameters and local variables.

## Example
```python
cents_by_category = {}
```

## Counter-example
```python
categories = {}
```

## Evidence
- spending/budget.py:14
- spending/budget.py:32
- spending/cli.py:59
- spending/storage.py:79
- spending/summary.py:27
- 7 of 7 dictionary constants, parameters and variables
- Exceptions: none found in all files of the scope
