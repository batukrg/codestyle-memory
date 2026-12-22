---
id: dependencies-003
category: dependencies
title: Use only the standard library
confidence: 0.7
evidence_count: 7
source_repo: project-b
---
## Rule
Solve tasks with the standard library (`argparse`, `datetime`, `json`, `os`, `sys`), never with third-party packages.

## Example
```python
import argparse
import datetime
import sys
```

## Evidence
- cli.py:1
- cli.py:2
- fines.py:1
- storage.py:1
- storage.py:2
- 7 of 7 imports in the source files that come from outside the project
- Exceptions: none found in all 6 source files
