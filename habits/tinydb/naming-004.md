---
id: naming-004
category: naming
title: "Give modules short one-word lowercase names"
confidence: 0.6
evidence_count: 8
source_repo: tinydb
---
## Rule
Name a module with one lowercase word for the thing it contains, usually without underscores.

## Example
```python
from .queries import QueryLike
from .storages import Storage
from .utils import LRUCache
```

## Evidence
- tinydb/table.py:1
- tinydb/queries.py:1
- tinydb/storages.py:1
- tinydb/operations.py:1
- 8 of 9 modules besides __init__.py
- Exceptions: tinydb/mypy_plugin.py:1
