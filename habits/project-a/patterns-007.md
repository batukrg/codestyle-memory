---
id: patterns-007
category: patterns
title: Return early instead of using else
confidence: 0.9
evidence_count: 23
source_repo: project-a
---
## Rule
Handle special cases first with an `if` that returns or raises, and continue without nesting. Do not write `else`, `elif` or conditional expressions.

## Example
```python
if loan.returned_on is not None:
    return False
return today > loan.due_on
```

## Counter-example
```python
if loan.returned_on is not None:
    return False
else:
    return today > loan.due_on
```

## Evidence
- catalog.py:57
- cli.py:39
- cli.py:81
- lending.py:108
- storage.py:48
- 23 of 23 `if` statements inside functions
- Exceptions: none found in the 6 source modules
