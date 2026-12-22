---
id: error_handling-005
category: error_handling
title: Catch named exception types as error
confidence: 0.6
evidence_count: 5
source_repo: project-a
---
## Rule
Name the exact exception types in an `except` clause and bind the exception to `error`. Never use a bare `except` or `except Exception`.

## Example
```python
except (OSError, ValueError, KeyError, TypeError) as error:
```

## Counter-example
```python
except Exception as e:
```

## Evidence
- cli.py:27
- cli.py:34
- cli.py:116
- storage.py:52
- storage.py:72
- 5 of 5 `except` clauses
- Exceptions: none found in the 6 source modules
