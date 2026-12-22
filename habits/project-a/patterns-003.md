---
id: patterns-003
category: patterns
title: Leave early with guard clauses instead of else
confidence: 0.9
evidence_count: 23
source_repo: project-a
---
## Rule
End every `if` block with `return` or `raise` and continue with the main path unindented. Do not write `else` or `elif`.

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
- cli.py:81
- lending.py:37
- lending.py:152
- storage.py:48
- 23 of 23 `if` statements inside functions; no `else` or `elif` in the source
