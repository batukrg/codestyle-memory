---
id: dependencies-003
category: dependencies
title: Group and sort imports
confidence: 0.7
evidence_count: 6
source_repo: project-c
---
## Rule
Put standard library imports first and own modules in a second group after a blank line. Sort each group by module name, and the names of one import with constants first, then classes, then functions.

## Example
```python
from datetime import date
from decimal import Decimal
from typing import Final, Optional

from spending.models import Expense
```

## Evidence
- spending/budget.py:3
- spending/cli.py:3
- spending/models.py:3
- spending/parsing.py:3
- spending/storage.py:3
- 6 of 6 source modules with imports
- Exceptions: none found in all files of the scope
