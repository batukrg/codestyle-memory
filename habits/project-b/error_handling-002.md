---
id: error_handling-002
category: error_handling
title: Return None on failure and start the result as None
confidence: 0.9
evidence_count: 21
source_repo: project-b
---
## Rule
Make `result = None` the first statement of any function that can fail or produce nothing, and overwrite it only on success. The caller then sees `None` as the failure signal.

## Example
```python
def parseCopies(copiesText):
    result = None
    # the number comes from the user as text
    try:
        result = int(copiesText)
    except ValueError:
        print('Error: %s is not a valid number of copies' % copiesText)
    return result
```

## Counter-example
```python
def parseCopies(copiesText):
    return int(copiesText)
```

## Evidence
- books.py:39
- members.py:2
- fines.py:10
- loans.py:57
- storage.py:12
- 21 of 21 functions that can return None; the other 10 always return a value
