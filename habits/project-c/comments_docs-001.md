---
id: comments_docs-001
category: comments_docs
title: Give every module, class and function a one-line docstring
confidence: 0.9
evidence_count: 34
source_repo: project-c
---
## Rule
Give every module, class and function a docstring of exactly one line in triple double quotes, without a period at the end. Do not describe parameters or return values in sections.

## Example
```python
def parse_cents(text: str) -> tuple[Optional[int], Optional[str]]:
    """Convert a decimal amount to whole cents"""
```

## Counter-example
```python
"""Convert a decimal amount to whole cents."""
```

## Evidence
- spending/models.py:1
- spending/models.py:11
- spending/budget.py:21
- spending/cli.py:16
- spending/storage.py:18
- 34 of 34 modules with code, classes and functions
- Exceptions: none found in all files of the scope
