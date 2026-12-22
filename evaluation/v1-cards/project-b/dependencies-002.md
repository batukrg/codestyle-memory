---
id: dependencies-002
category: dependencies
title: Use only the standard library
confidence: 0.9
evidence_count: 7
source_repo: project-b
---
## Rule
Solve tasks with the standard library (`argparse` for the command line, `json` for storage, `datetime` for dates). Do not add third-party packages.

## Example
```python
import argparse
import datetime
import sys
```

## Counter-example
```python
import click
```

## Evidence
- cli.py:1
- cli.py:2
- storage.py:1
- loans.py:1
- 7 of 7 imports of code from outside the project are standard library
