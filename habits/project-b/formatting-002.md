---
id: formatting-002
category: formatting
title: Format text with the percent operator
confidence: 0.9
evidence_count: 21
source_repo: project-b
---
## Rule
Insert values into text with the `%` operator, never with f-strings or `str.format`. Pass one value directly and several values as a tuple.

## Example
```python
result = '%s owes %d' % (options.memberId, totalFine)
```

## Counter-example
```python
result = f'{options.memberId} owes {totalFine}'
```

## Evidence
- cli.py:78
- books.py:10
- books.py:53
- loans.py:79
- storage.py:40
- 21 of 21 formatted strings in the source files
- Exceptions: none found in all 6 source files
