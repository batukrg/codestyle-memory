---
id: formatting-002
category: formatting
title: "Use triple double quotes for docstrings"
confidence: 0.9
evidence_count: 91
source_repo: tinydb
---
## Rule
Always write docstrings with triple double quotes.

## Example
```python
"""
Utility functions.
"""
```

## Evidence
- tinydb/utils.py:1
- tinydb/database.py:88
- tinydb/table.py:102
- tinydb/queries.py:104
- 91 of 91 triple-quoted strings in the package
- Exceptions: none found in all tinydb/*.py files
