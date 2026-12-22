---
id: error_handling-003
category: error_handling
title: Catch only the specific exceptions the operation can raise
confidence: 0.9
evidence_count: 6
source_repo: project-b
---
## Rule
Name the exact exception types in `except`, as a tuple if there are several, and convert them on the spot into an error message. Never use a bare `except` or `except Exception`.

## Example
```python
try:
    result = datetime.date.fromisoformat(dateText)
except (TypeError, ValueError):
    print('Error: %s is not a valid date' % dateText)
```

## Counter-example
```python
except Exception:
    print('Error: something went wrong')
```

## Evidence
- fines.py:14
- books.py:23
- books.py:43
- members.py:20
- storage.py:22
- 6 of 6 handlers
