---
id: dependencies-004
category: dependencies
title: "Separate import groups with a blank line"
confidence: 0.6
evidence_count: 5
source_repo: tinydb
---
## Rule
Order imports as standard library, third party, own package and put one blank line between the groups.

## Example
```python
import re
from collections.abc import Mapping, Callable, Sequence
from typing import Any, Union, Optional, NoReturn, Protocol

from .utils import freeze
```

## Evidence
- tinydb/queries.py:23
- tinydb/table.py:16
- tinydb/database.py:7
- tinydb/middlewares.py:7
- tinydb/mypy_plugin.py:4
- 5 of 5 modules with more than one import group
- Exceptions: none found in all tinydb/*.py files
