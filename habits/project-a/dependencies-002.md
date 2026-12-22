---
id: dependencies-002
category: dependencies
title: Group and sort imports
confidence: 0.6
evidence_count: 5
source_repo: project-a
---
## Rule
Put standard library imports first and project imports second, separated by a blank line. In each group write plain `import` lines before `from` lines and sort both alphabetically, one module per line.

## Example
```python
import json
from dataclasses import asdict
from datetime import date

from errors import StorageError
from models import Book, Library, Loan, Member
```

## Evidence
- catalog.py:3
- cli.py:3
- lending.py:3
- models.py:3
- storage.py:3
- 5 of 5 source modules with imports
- Exceptions: none found in the 6 source modules
