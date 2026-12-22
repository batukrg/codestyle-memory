---
id: error_handling-001
category: error_handling
title: Return a value and error pair instead of raising
confidence: 0.7
evidence_count: 13
source_repo: project-c
---
## Rule
Let a function that can fail return a tuple `(value, error)`, where `error` is a message string: `(value, None)` on success and `(None, message)` on failure. Never raise exceptions for expected failures or define exception classes.

## Example
```python
def normalize_category(text: str) -> tuple[str | None, str | None]:
    """Bring a category name to its stored form"""
    category = " ".join(text.lower().split())
    if not category:
        return None, 'category is empty'
    return category, None
```

## Counter-example
```python
raise ValueError("category is empty")
```

## Evidence
- spending/parsing.py:14
- spending/parsing.py:29
- spending/storage.py:17
- spending/storage.py:74
- spending/cli.py:86
- 13 of 13 functions that can fail; there is no `raise` in the package
- Exceptions: none found in all files of the scope
