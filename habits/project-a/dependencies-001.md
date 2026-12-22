---
id: dependencies-001
category: dependencies
title: Import names with from imports
confidence: 0.8
evidence_count: 24
source_repo: project-a
---
## Rule
Usually import the needed names with `from module import name`, also for project modules. Exception: `json` and `sys`, which are imported as modules.

## Example
```python
from dataclasses import replace
from datetime import date, timedelta
```

## Counter-example
```python
import dataclasses
import datetime
```

## Evidence
- catalog.py:3
- cli.py:4
- lending.py:4
- storage.py:6
- storage.py:10
- 24 of 26 import statements
- Exceptions: cli.py:3 (`import sys`), storage.py:3 (`import json`)
