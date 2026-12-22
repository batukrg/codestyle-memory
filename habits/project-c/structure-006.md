---
id: structure-006
category: structure
title: Define helpers above the functions that call them
confidence: 0.7
evidence_count: 14
source_repo: project-c
---
## Rule
Order the functions of a module bottom-up: a helper stands above the functions that call it, and the entry point comes last.

## Example
```python
def parse_month(text: str) -> tuple[Optional[str], Optional[str]]:
    """Check a month written as year and month number"""
    first_day, error = parse_day("{}-01".format(text.strip()))
```

## Evidence
- spending/budget.py:40
- spending/cli.py:88
- spending/parsing.py:61
- spending/storage.py:40
- spending/summary.py:36
- 14 of 14 caller and helper pairs within a module
- Exceptions: none found in all files of the scope
