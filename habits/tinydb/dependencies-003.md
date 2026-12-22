---
id: dependencies-003
category: dependencies
title: "Import io, json, os, re and warnings as modules"
confidence: 0.9
evidence_count: 20
source_repo: tinydb
---
## Rule
Import io, json, os, re and warnings as whole modules and call their functions with the prefix. Import names from typing, abc, collections and collections.abc with `from ... import`. Aliases are never used.

## Example
```python
import json
import os
from abc import ABC, abstractmethod
from typing import Any, Optional
```

## Evidence
- tinydb/storages.py:7
- tinydb/storages.py:8
- tinydb/queries.py:19
- tinydb/storages.py:10
- tinydb/utils.py:7
- 20 of 20 standard library import statements
- Exceptions: none found in all tinydb/*.py files
