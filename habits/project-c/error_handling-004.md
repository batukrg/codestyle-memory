---
id: error_handling-004
category: error_handling
title: Catch specific exceptions around one statement and return a message
confidence: 0.6
evidence_count: 4
source_repo: project-c
---
## Rule
Keep a single statement in the `try` block, catch only the specific exception types it can raise and turn them into a returned error message.

## Example
```python
try:
    return date.fromisoformat(text.strip()), None
except ValueError:
    return None, 'invalid date: {}'.format(text)
```

## Counter-example
```python
except Exception:
```

## Evidence
- spending/parsing.py:16
- spending/parsing.py:31
- spending/storage.py:21
- spending/storage.py:66
- 4 of 4 `try` statements
- Exceptions: none found in all files of the scope
