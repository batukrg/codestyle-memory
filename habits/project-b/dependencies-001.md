---
id: dependencies-001
category: dependencies
title: Import whole modules
confidence: 0.9
evidence_count: 16
source_repo: project-b
---
## Rule
Import whole modules with `import module` and call their functions through the module name. Never use `from ... import` or an alias.

## Example
```python
import datetime

import members
```

## Counter-example
```python
from members import findMember
```

## Evidence
- cli.py:1
- cli.py:5
- fines.py:3
- loans.py:4
- storage.py:1
- 16 of 16 imports in the source files
- Exceptions: none found in all 6 source files
