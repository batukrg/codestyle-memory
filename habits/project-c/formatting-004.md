---
id: formatting-004
category: formatting
title: Format text with str.format
confidence: 0.9
evidence_count: 16
source_repo: project-c
---
## Rule
Insert values into text with `str.format` and positional `{}` placeholders without names or numbers. Never use f-strings, `%` formatting or `+` for this.

## Example
```python
return None, "invalid budget row: {}".format(row)
```

## Counter-example
```python
return None, f"invalid budget row: {row}"
```

## Evidence
- spending/budget.py:50
- spending/cli.py:27
- spending/parsing.py:19
- spending/storage.py:25
- spending/summary.py:13
- 16 of 16 places that insert values into text
- Exceptions: none found in all files of the scope
