---
id: formatting-002
category: formatting
title: Format strings with the percent operator
confidence: 0.9
evidence_count: 21
source_repo: project-b
---
## Rule
Build text with `'...' % value`, or `% (a, b)` for several values, with `%s` for text and `%d` for numbers. Do not use f-strings, `str.format` or string concatenation.

## Example
```python
result = '%s returned %s, fine %d' % (options.memberId, options.bookId, fine)
```

## Counter-example
```python
result = f'{options.memberId} returned {options.bookId}, fine {fine}'
```

## Evidence
- cli.py:69
- books.py:53
- loans.py:97
- storage.py:40
- members.py:9
- 21 of 21 formatted strings
