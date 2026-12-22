---
id: error_handling-005
category: error_handling
title: Write error messages as lowercase fragments
confidence: 0.7
evidence_count: 11
source_repo: project-c
---
## Rule
Write an error message as a short lowercase fragment without a period. If there is an offending value or cause, add it after a colon.

## Example
```python
return None, "amount out of range: {}".format(text)
```

## Counter-example
```python
return None, "Invalid amount."
```

## Evidence
- spending/parsing.py:19
- spending/parsing.py:34
- spending/parsing.py:49
- spending/storage.py:25
- spending/storage.py:82
- 11 of 11 returned error messages
- Exceptions: none found in all files of the scope
