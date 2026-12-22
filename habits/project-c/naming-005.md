---
id: naming-005
category: naming
title: Give modules one-word lowercase names
confidence: 0.7
evidence_count: 6
source_repo: project-c
---
## Rule
Name a source module with a single lowercase word for its subject, without underscores.

## Example
```python
from spending.models import (
```

## Evidence
- spending/budget.py:1
- spending/cli.py:1
- spending/models.py:1
- spending/parsing.py:1
- spending/storage.py:1
- 6 of 6 source modules (`__init__.py` not counted)
- Exceptions: none found in all files of the scope
