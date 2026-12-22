---
id: comments_docs-002
category: comments_docs
title: Start function and class docstrings with an imperative verb
confidence: 0.9
evidence_count: 28
source_repo: project-c
---
## Rule
Start the docstring of a function or class with a verb in the imperative ("Load", "Describe", "Hold").

## Example
```python
class LoadReport(NamedTuple):
    """Hold the expenses of a file and the lines that could not be read"""
```

## Counter-example
```python
"""Loads the valid expenses"""
```

## Evidence
- spending/models.py:11
- spending/budget.py:34
- spending/parsing.py:30
- spending/storage.py:39
- spending/summary.py:17
- 28 of 28 function and class docstrings
- Exceptions: none found in all files of the scope
