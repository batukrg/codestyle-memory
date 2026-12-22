---
id: dependencies-005
category: dependencies
title: "Handle file paths with os.path"
confidence: 0.6
evidence_count: 3
source_repo: tinydb
---
## Rule
Inspect paths and create directories with `os.path` and `os.makedirs`, not with pathlib. Paths are plain strings.

## Example
```python
base_dir = os.path.dirname(path)
if base_dir and not os.path.exists(base_dir):
    os.makedirs(base_dir)
```

## Evidence
- tinydb/storages.py:24
- tinydb/storages.py:27
- tinydb/storages.py:28
- 3 of 3 path operations in the package
- Exceptions: none found in all tinydb/*.py files
