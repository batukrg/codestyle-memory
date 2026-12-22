---
id: formatting-001
category: formatting
title: Use double quotes for strings
confidence: 0.9
evidence_count: 73
source_repo: project-a
---
## Rule
Write string literals in double quotes, and docstrings in triple double quotes.

## Example
```python
return "No books"
```

## Evidence
- catalog.py:54
- cli.py:40
- cli.py:65
- storage.py:21
- storage.py:51
- 73 of 73 string literals, 37 of 37 triple-quoted strings
- Exceptions: none found in the 6 source modules
