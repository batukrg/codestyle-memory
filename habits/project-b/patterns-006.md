---
id: patterns-006
category: patterns
title: Return output text and print it only in main
confidence: 0.7
evidence_count: 9
source_repo: project-b
---
## Rule
Let functions that create normal output return it as text, and print it only in `main`. Error messages are the exception: they are printed where the error occurs.

## Example
```python
        result = 'Added member %s' % member['memberId']
    return result
```

## Evidence
- cli.py:42
- cli.py:60
- cli.py:78
- books.py:58
- loans.py:102
- 9 of 9 functions that create normal output
- Exceptions: none found in all 6 source files (the only print without `Error: ` is cli.py:116 in `main`)
