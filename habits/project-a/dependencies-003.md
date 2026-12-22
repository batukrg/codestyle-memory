---
id: dependencies-003
category: dependencies
title: Use only the standard library in application code
confidence: 0.7
evidence_count: 14
source_repo: project-a
---
## Rule
Build application code on the standard library, for example `argparse` for the command line, `json` for storage and `dataclasses` for records. Do not add third-party packages such as click or pydantic for these jobs.

## Example
```python
from argparse import ArgumentParser, Namespace
```

## Counter-example
```python
import click
```

## Evidence
- cli.py:4
- cli.py:6
- models.py:3
- storage.py:3
- storage.py:4
- 14 of 14 imports from outside the project
- Exceptions: none found in the 6 source modules (pytest appears only in tests)
