---
id: patterns-007
category: patterns
title: Store dates as ISO text
confidence: 0.6
evidence_count: 4
source_repo: project-b
---
## Rule
Handle dates with `datetime.date` and convert them with `isoformat()` and `date.fromisoformat()`, never with `strftime` or `strptime`. Keep the ISO text in stored records.

## Example
```python
loan['returnedOn'] = today.isoformat()
```

## Counter-example
```python
loan['returnedOn'] = today.strftime('%d.%m.%Y')
```

## Evidence
- cli.py:25
- fines.py:13
- loans.py:70
- loans.py:88
- 4 of 4 conversions between dates and text
- Exceptions: none found in all 6 source files
