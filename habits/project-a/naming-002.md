---
id: naming-002
category: naming
title: Name variables in snake_case with full words
confidence: 0.7
evidence_count: 14
source_repo: project-a
---
## Rule
Name multi-word variables in snake_case and spell the words out instead of abbreviating them.

## Example
```python
temporary_path = path.with_name(f"{path.name}.tmp")
```

## Evidence
- storage.py:67
- lending.py:107
- lending.py:178
- lending.py:179
- cli.py:64
- 14 of 14 multi-word variables that are not constants
- Exceptions: none found in the 6 source modules
