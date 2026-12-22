---
id: formatting-005
category: formatting
title: Put no blank lines inside functions
confidence: 0.9
evidence_count: 31
source_repo: project-b
---
## Rule
Write a function body without blank lines and separate its steps with a comment line instead. Put two blank lines between functions.

## Example
```python
    options = buildParser().parse_args(arguments)
    today = fines.parseDate(options.date)
    # save and confirm only when the command worked
    if today is not None:
```

## Evidence
- cli.py:105
- loans.py:56
- storage.py:37
- books.py:48
- 31 of 31 functions in the source files
- Exceptions: none found in all 6 source files
