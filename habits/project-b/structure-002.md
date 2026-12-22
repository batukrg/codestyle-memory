---
id: structure-002
category: structure
title: Return one variable named result at the end
confidence: 0.9
evidence_count: 31
source_repo: project-b
---
## Rule
Collect the return value in a variable named `result` and end the function with `return result`, its only return statement. Never return early and never return an expression directly.

## Example
```python
def runBooks(library, options, today):
    # show the whole catalog
    result = books.formatBooks(library)
    return result
```

## Counter-example
```python
def runBooks(library, options, today):
    return books.formatBooks(library)
```

## Evidence
- cli.py:85
- books.py:35
- loans.py:53
- storage.py:8
- fines.py:41
- 31 of 31 functions in the source files
- Exceptions: none found in all 6 source files
