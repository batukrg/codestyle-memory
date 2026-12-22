---
id: dependencies-002
category: dependencies
title: Import names directly with from-imports
confidence: 0.9
evidence_count: 24
source_repo: project-a
---
## Rule
Import the needed names with absolute `from module import name` statements, also from the project's own modules. Do not use relative or wildcard imports.

## Example
```python
from errors import StorageError
from models import Book, Library, Loan, Member
```

## Counter-example
```python
import models

book = models.Book("b1", "Dune", "Frank Herbert")
```

## Evidence
- catalog.py:5
- cli.py:10
- lending.py:6
- storage.py:10
- 24 of 26 imports; cli.py:3 (`import sys`) and storage.py:3 (`import json`) import the module; no relative imports
