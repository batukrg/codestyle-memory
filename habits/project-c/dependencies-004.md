---
id: dependencies-004
category: dependencies
title: Use only the standard library in the package
confidence: 0.7
evidence_count: 6
source_repo: project-c
---
## Rule
Write package code with the standard library only (`argparse`, `csv`, `decimal`, `pathlib`). Third-party packages appear only in tests.

## Example
```python
from csv import Error as CsvError
from csv import reader, writer
from pathlib import Path
from typing import Final, Optional
```

## Evidence
- spending/cli.py:3
- spending/models.py:3
- spending/parsing.py:3
- spending/storage.py:3
- spending/summary.py:3
- 6 of 6 source modules with code
- Exceptions: none found in all files of the scope
