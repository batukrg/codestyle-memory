---
id: dependencies-001
category: dependencies
title: Import whole modules and use qualified names
confidence: 0.9
evidence_count: 16
source_repo: project-b
---
## Rule
Import modules with `import module` and call members through the module name, for own modules as well as the standard library. Do not use `from ... import`, relative imports or aliases.

## Example
```python
import datetime

import members
```

## Counter-example
```python
from datetime import date
from members import findMember
```

## Evidence
- fines.py:1
- fines.py:3
- cli.py:5
- loans.py:4
- storage.py:2
- 16 of 16 imports
