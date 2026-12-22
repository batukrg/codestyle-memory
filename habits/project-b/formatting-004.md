---
id: formatting-004
category: formatting
title: End multi-line dictionaries with a trailing comma
confidence: 0.6
evidence_count: 4
source_repo: project-b
---
## Rule
When a dictionary literal spans several lines, put one item on each line, a comma after the last item and the closing brace on its own line.

## Example
```python
result = {
    'books': dict(content['books']),
    'members': dict(content['members']),
    'loans': list(content['loans']),
}
```

## Evidence
- cli.py:18
- cli.py:101
- loans.py:71
- storage.py:20
- 4 of 4 dict literals that span several lines
- Exceptions: none found in all 6 source files
