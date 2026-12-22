---
id: comments_docs-004
category: comments_docs
title: "Start function docstrings with an imperative verb"
confidence: 0.8
evidence_count: 68
source_repo: tinydb
---
## Rule
Start the summary of a function docstring with an imperative verb (Get, Insert, Return, Forward). Exceptions: a shorthand alias and an optional hook.

## Example
```python
"""
Return the ID for a newly inserted document.
"""
```

## Counter-example
```python
"""
Returns the ID for a newly inserted document.
"""
```

## Evidence
- tinydb/table.py:785
- tinydb/table.py:141
- tinydb/database.py:112
- tinydb/utils.py:151
- tinydb/storages.py:17
- 68 of 70 function docstrings
- Exceptions: tinydb/queries.py:574, tinydb/storages.py:72
