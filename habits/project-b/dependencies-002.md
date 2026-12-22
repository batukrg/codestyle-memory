---
id: dependencies-002
category: dependencies
title: Group and sort imports
confidence: 0.6
evidence_count: 4
source_repo: project-b
---
## Rule
Put standard library imports first, then a blank line, then the imports of the project. Sort each group alphabetically and import one module per line.

## Example
```python
import datetime

import books
import fines
import members
```

## Evidence
- cli.py:1
- fines.py:1
- loans.py:1
- storage.py:1
- 4 of 4 source modules that import something
- Exceptions: none found in all 6 source files
