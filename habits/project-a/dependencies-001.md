---
id: dependencies-001
category: dependencies
title: Use only the standard library in application code
confidence: 0.9
evidence_count: 14
source_repo: project-a
---
## Rule
Solve application needs with the standard library, e.g. `argparse` for the command line, `dataclasses` for records, `json` and `pathlib` for storage. Use a third-party package only for tests (`pytest`).

## Example
```python
import sys
from argparse import ArgumentParser, Namespace
from datetime import date
from pathlib import Path
```

## Counter-example
```python
import click
from pydantic import BaseModel
```

## Evidence
- cli.py:4
- cli.py:6
- storage.py:3
- storage.py:4
- models.py:3
- 14 of 14 imports from outside the project in source files; no third-party import
