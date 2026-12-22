---
id: formatting-003
category: formatting
title: Allow lines up to 100 characters
confidence: 0.7
evidence_count: 7
source_repo: project-b
---
## Rule
Keep a statement on one line up to 100 characters instead of wrapping it at 79. Wrap it when it would be longer.

## Example
```python
            result = {'bookId': bookId, 'title': title, 'author': author, 'copies': copies}
```

## Evidence
- books.py:7
- cli.py:40
- loans.py:79
- storage.py:40
- cli.py:69
- 7 of 7 source lines longer than 79 characters stay within 100
- Exceptions: none found in all 6 source files (longest line: 95)
