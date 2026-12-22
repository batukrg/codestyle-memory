---
id: naming-009
category: naming
title: Call a caught exception problem
confidence: 0.3
evidence_count: 2
source_repo: project-c
---
## Rule
Bind a caught exception to the name `problem`; the name `error` is kept for returned error messages.

## Example
```python
except OSError as problem:
    return None, 'cannot write {}: {}'.format(path, problem)
```

## Counter-example
```python
except OSError as error:
```

## Evidence
- spending/storage.py:24
- spending/storage.py:69
- 2 of 2 except clauses that bind a name
- Exceptions: none found in all files of the scope
