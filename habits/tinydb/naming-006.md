---
id: naming-006
category: naming
title: "Use lowercase names for overridable class settings"
confidence: 0.6
evidence_count: 7
source_repo: tinydb
---
## Rule
Name class attributes that subclasses may override in lowercase snake_case, and usually not as UPPER_CASE constants.

## Example
```python
default_table_name = '_default'
```

## Evidence
- tinydb/database.py:75
- tinydb/database.py:80
- tinydb/database.py:85
- tinydb/table.py:78
- tinydb/table.py:93
- 7 of 8 public class-level settings
- Exceptions: tinydb/middlewares.py:86
