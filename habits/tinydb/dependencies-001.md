---
id: dependencies-001
category: dependencies
title: "Import package siblings with relative imports"
confidence: 0.6
evidence_count: 12
source_repo: tinydb
---
## Rule
Import other modules of the same package with a leading dot and name the objects. Exception: one module imports from the package root absolutely.

## Example
```python
from .queries import QueryLike
from .storages import Storage
```

## Evidence
- tinydb/table.py:16
- tinydb/table.py:17
- tinydb/queries.py:23
- tinydb/database.py:10
- tinydb/__init__.py:28
- 12 of 13 imports of package code inside the package
- Exceptions: tinydb/middlewares.py:7
