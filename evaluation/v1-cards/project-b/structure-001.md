---
id: structure-001
category: structure
title: End each function with a single return result
confidence: 0.9
evidence_count: 31
source_repo: project-b
---
## Rule
Store the return value in a local variable named `result` and give every function exactly one `return result`, as its last statement, even when it only forwards one call. Do not use early returns, guard clauses, `break` or `continue`; set the result variable and let control reach the end.

## Example
```python
def loadLibrary(filePath):
    result = None
    # start from scratch when nothing was saved yet
    if os.path.exists(filePath):
        result = readLibrary(filePath)
    else:
        result = createLibrary()
    return result
```

## Counter-example
```python
def loadLibrary(filePath):
    if not os.path.exists(filePath):
        return createLibrary()
    return readLibrary(filePath)
```

## Evidence
- storage.py:34
- loans.py:22
- loans.py:53
- fines.py:41
- cli.py:118
- 31 of 31 functions have one return, `return result` on the last line; 0 `break` or `continue`
