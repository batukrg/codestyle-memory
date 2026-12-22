---
id: naming-008
category: naming
title: Put the unit in names of money and percentage values
confidence: 0.9
evidence_count: 21
source_repo: project-c
---
## Rule
End the name of a number that holds money with `_cents` and of a percentage with `_percent`, also in record fields and constants. For a dictionary, put the unit in the value part: `limit_cents_by_category`.

## Example
```python
category: str
total_cents: int
share_percent: int
```

## Counter-example
```python
total: int
share: int
```

## Evidence
- spending/models.py:15
- spending/models.py:31
- spending/budget.py:13
- spending/parsing.py:10
- spending/summary.py:29
- 21 of 21 names of money or percentage numbers (fields, parameters, variables, constants)
- Exceptions: none found in all files of the scope
