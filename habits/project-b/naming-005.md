---
id: naming-005
category: naming
title: Name source modules with one lowercase word
confidence: 0.7
evidence_count: 6
source_repo: project-b
---
## Rule
Name a source module with a single lowercase word for its subject, in the plural when it holds functions about one kind of record (`books`, `loans`).

## Example
```python
import books
import fines
import loans
```

## Evidence
- books.py:1
- fines.py:1
- loans.py:1
- members.py:1
- storage.py:1
- 6 of 6 source modules
- Exceptions: none found in all 6 source files
