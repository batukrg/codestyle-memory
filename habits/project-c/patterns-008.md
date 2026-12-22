---
id: patterns-008
category: patterns
title: Keep fixed sets of values as string constants
confidence: 0.3
evidence_count: 2
source_repo: project-c
---
## Rule
Define the allowed values of a field as separate string constants, not as an `Enum`.

## Example
```python
WARNING_LEVEL: Final = 'warning'
EXCEEDED_LEVEL: Final = "exceeded"
```

## Evidence
- spending/models.py:6
- spending/models.py:7
- 2 of 2 values of the only fixed set (the alert level)
- Exceptions: none found in all files of the scope
