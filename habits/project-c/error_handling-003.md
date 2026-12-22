---
id: error_handling-003
category: error_handling
title: Compare with None explicitly
confidence: 0.9
evidence_count: 19
source_repo: project-c
---
## Rule
Test optional values with `is None` or `is not None`, never by truthiness.

## Example
```python
limit_cents = limit_cents_by_category.get(entry.category)
if limit_cents is None:
    continue
```

## Counter-example
```python
if error:
```

## Evidence
- spending/budget.py:38
- spending/budget.py:41
- spending/cli.py:18
- spending/parsing.py:40
- spending/storage.py:54
- 19 of 19 `if` tests of values that can be None
- Exceptions: none found in all files of the scope
