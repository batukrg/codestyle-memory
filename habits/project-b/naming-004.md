---
id: naming-004
category: naming
title: Name record keys in camelCase
confidence: 0.7
evidence_count: 6
source_repo: project-b
---
## Rule
Write multi-word dictionary keys of data records in camelCase. The keys of command tables are command names, which use hyphens instead.

## Example
```python
result = {'memberId': memberId, 'name': name}
```

## Evidence
- books.py:7
- loans.py:68
- loans.py:69
- loans.py:70
- loans.py:71
- 6 of 6 multi-word keys in the dict literals that create records
- Exceptions: none found in all 6 source files
