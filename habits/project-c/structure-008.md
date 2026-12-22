---
id: structure-008
category: structure
title: Leave early instead of using else
confidence: 0.9
evidence_count: 31
source_repo: project-c
---
## Rule
Handle special cases first with an `if` that leaves by `return` or `continue`, or that only adds a step. Never write `else`, `elif` or a conditional expression.

## Example
```python
if spent_cents > limit_cents:
    return EXCEEDED_LEVEL
if spent_cents * FULL_PERCENT >= limit_cents * WARNING_PERCENT:
    return WARNING_LEVEL
return None
```

## Counter-example
```python
if spent_cents > limit_cents:
    return EXCEEDED_LEVEL
else:
    return None
```

## Evidence
- spending/budget.py:22
- spending/budget.py:38
- spending/parsing.py:20
- spending/storage.py:19
- spending/storage.py:45
- 31 of 31 `if` statements have no `else` or `elif`
- Exceptions: none found in all files of the scope
