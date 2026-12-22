---
id: structure-003
category: structure
title: "Keep nested functions free of docstrings and return types"
confidence: 0.9
evidence_count: 26
source_repo: tinydb
---
## Rule
Never add a docstring or a return annotation to a function defined inside another function.

## Example
```python
def test(value):
    if not isinstance(value, str):
        return False

    return re.match(regex, value, flags) is not None
```

## Evidence
- tinydb/queries.py:382
- tinydb/operations.py:20
- tinydb/table.py:165
- tinydb/table.py:485
- tinydb/mypy_plugin.py:21
- 26 of 26 nested functions in the package
- Exceptions: none found in all tinydb/*.py files
