---
id: comments_docs-013
category: comments_docs
title: "Document public class attributes with #: comments"
confidence: 0.7
evidence_count: 8
source_repo: tinydb
---
## Rule
Always document public class-level attributes with `#:` comment lines directly above them, not in the class docstring alone.

## Example
```python
#: The number of write operations to cache before writing to disc
WRITE_CACHE_SIZE = 1000
```

## Evidence
- tinydb/middlewares.py:85
- tinydb/database.py:77
- tinydb/table.py:75
- tinydb/table.py:80
- tinydb/table.py:90
- 8 of 8 public class-level settings
- Exceptions: none found in all tinydb/*.py files
