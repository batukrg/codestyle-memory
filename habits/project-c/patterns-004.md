---
id: patterns-004
category: patterns
title: Convert dates with ISO methods
confidence: 0.7
evidence_count: 6
source_repo: project-c
---
## Rule
Convert between dates and text with `date.fromisoformat` and `isoformat`, not with `strptime` or `strftime`.

## Example
```python
return date.fromisoformat(text.strip()), None
```

## Counter-example
```python
spent_on.strftime('%Y-%m-%d')
```

## Evidence
- spending/cli.py:79
- spending/parsing.py:32
- spending/parsing.py:42
- spending/storage.py:31
- spending/summary.py:21
- 6 of 6 conversions between dates and text
- Exceptions: none found in all files of the scope
