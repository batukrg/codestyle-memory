---
id: comments_docs-004
category: comments_docs
title: Leave private functions without a docstring
confidence: 0.7
evidence_count: 12
source_repo: project-a
---
## Rule
Do not write a docstring for a function whose name starts with an underscore. Let its name and type hints explain it.

## Example
```python
def _parse_optional_date(text: str | None) -> date | None:
    if text is None:
        return None
    return date.fromisoformat(text)
```

## Evidence
- catalog.py:9
- cli.py:31
- cli.py:80
- lending.py:20
- storage.py:28
- 12 of 12 private functions
- Exceptions: none found in the 6 source modules
