---
id: naming-008
category: naming
title: Give internal functions no leading underscore
confidence: 0.7
evidence_count: 12
source_repo: project-b
---
## Rule
Give a function a plain name even if only its own module calls it. Never mark it with a leading underscore.

## Example
```python
def readLibrary(filePath):
```

## Counter-example
```python
def _readLibrary(filePath):
```

## Evidence
- storage.py:11
- loans.py:11
- loans.py:25
- cli.py:22
- 12 of 12 functions that are used only inside their own source module
- Exceptions: none found in all 6 source files
