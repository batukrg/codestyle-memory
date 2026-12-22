---
id: naming-005
category: naming
title: Name modules with one lowercase word
confidence: 0.7
evidence_count: 6
source_repo: project-a
---
## Rule
Name a source module with a single lowercase word for the topic it covers, such as `storage` or `errors`. Do not use compound names or suffixes such as `_utils`.

## Example
```python
from storage import load_library, save_library
```

## Evidence
- catalog.py:1
- cli.py:1
- errors.py:1
- lending.py:1
- storage.py:1
- 6 of 6 source modules
- Exceptions: none found in the 6 source modules
