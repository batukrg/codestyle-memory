---
id: error_handling-002
category: error_handling
title: Check a returned error right after the call
confidence: 0.8
evidence_count: 16
source_repo: project-c
---
## Rule
Unpack the result into `value, error` and test `if error is not None:` on the next line, leaving the step there, usually with `return None, error`. Exception: the script block at the end of the program tests `if error is None:` to print the output.

## Example
```python
category, error = normalize_category(category_text)
if error is not None:
    return None, error
```

## Evidence
- spending/cli.py:17
- spending/cli.py:53
- spending/parsing.py:61
- spending/storage.py:40
- spending/storage.py:86
- 16 of 17 calls whose error is unpacked
- Exceptions: spending/cli.py:96
