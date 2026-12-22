---
id: formatting-001
category: formatting
title: Use single quotes for strings
confidence: 0.9
evidence_count: 121
source_repo: project-b
---
## Rule
Write all string literals in single quotes, including dict keys and messages.

## Example
```python
result = {'books': {}, 'members': {}, 'loans': []}
```

## Counter-example
```python
result = {"books": {}, "members": {}, "loans": []}
```

## Evidence
- storage.py:7
- loans.py:21
- cli.py:12
- books.py:55
- 121 of 121 string literals
