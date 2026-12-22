---
id: patterns-006
category: patterns
title: Choose by dictionary lookup
confidence: 0.3
evidence_count: 2
source_repo: project-c
---
## Rule
Map a command or level to its function or template in a constant dictionary and look it up, instead of a chain of `if` statements.

## Example
```python
HANDLER_BY_COMMAND: Final = {
    "add": run_add,
    'summary': run_summary,
}
```

## Evidence
- spending/cli.py:89
- spending/budget.py:50
- 2 of 2 places that select a handler or template by a fixed value
- Exceptions: none found in all files of the scope
