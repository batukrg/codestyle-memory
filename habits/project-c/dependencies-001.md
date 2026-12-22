---
id: dependencies-001
category: dependencies
title: Import names with from imports
confidence: 0.9
evidence_count: 28
source_repo: project-c
---
## Rule
Always import the needed names with `from module import name`, also from the standard library, and use them without a module prefix. Never write a plain `import module`.

## Example
```python
from argparse import ArgumentParser, Namespace
from datetime import date
from pathlib import Path
from sys import argv, exit
from typing import Final, Optional
```

## Counter-example
```python
import sys
```

## Evidence
- spending/budget.py:3
- spending/cli.py:6
- spending/models.py:3
- spending/parsing.py:4
- spending/storage.py:4
- 28 of 28 import statements
- Exceptions: none found in all files of the scope
