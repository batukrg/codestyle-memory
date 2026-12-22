---
id: error_handling-004
category: error_handling
title: Catch only named exception types
confidence: 0.7
evidence_count: 6
source_repo: project-b
---
## Rule
Name the exact exception types in an `except` clause, as a tuple if there are several. Never use a bare `except` or `except Exception`.

## Example
```python
    except (TypeError, ValueError):
```

## Counter-example
```python
    except Exception:
```

## Evidence
- books.py:23
- books.py:43
- fines.py:14
- storage.py:22
- storage.py:49
- 6 of 6 except clauses in the source files
- Exceptions: none found in all 6 source files
