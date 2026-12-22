---
id: patterns-008
category: patterns
title: Handle paths with os and os.path
confidence: 0.7
evidence_count: 8
source_repo: project-b
---
## Rule
Build and inspect paths with `os.path` and change the file system with `os` functions, never with `pathlib`.

## Example
```python
folderPath = os.path.dirname(os.path.abspath(filePath))
```

## Counter-example
```python
folderPath = Path(filePath).resolve().parent
```

## Evidence
- storage.py:30
- storage.py:39
- storage.py:40
- storage.py:43
- storage.py:47
- 8 of 8 path and file system calls
- Exceptions: none found in all 6 source files
