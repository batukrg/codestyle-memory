---
id: comments_docs-005
category: comments_docs
title: Write no inline comments
confidence: 0.7
evidence_count: 6
source_repo: project-a
---
## Rule
Do not write `#` comments. Explain code through names and docstrings.

## Example
```python
days_late = ((loan.returned_on or today) - loan.due_on).days
if days_late <= 0:
    return 0
```

## Counter-example
```python
# not late, so nothing to pay
if days_late <= 0:
    return 0
```

## Evidence
- lending.py:107
- storage.py:67
- cli.py:64
- 6 of 6 source modules contain no comment
- Exceptions: none found by a tokenizer search of the 6 source modules
