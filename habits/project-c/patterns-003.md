---
id: patterns-003
category: patterns
title: Handle paths and files with pathlib
confidence: 0.7
evidence_count: 6
source_repo: project-c
---
## Rule
Pass file locations as `Path` objects and use their methods: `path.open`, `path.exists`, `path.stat`. Do not use the built-in `open` or `os.path`.

## Example
```python
with path.open('a', encoding=ENCODING, newline="") as file:
```

## Counter-example
```python
with open(path, "a") as file:
```

## Evidence
- spending/storage.py:19
- spending/storage.py:22
- spending/storage.py:64
- spending/storage.py:67
- spending/cli.py:68
- 6 of 6 lines that create, inspect or open a path
- Exceptions: none found in all files of the scope
