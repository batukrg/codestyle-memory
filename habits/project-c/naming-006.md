---
id: naming-006
category: naming
title: Start function names with a verb
confidence: 0.8
evidence_count: 21
source_repo: project-c
---
## Rule
Start a function name with a verb that says what it does (`parse_`, `load_`, `render_`, `build_`). Exceptions: the entry point `main` and converters named `<source>_to_<target>`.

## Example
```python
def render_alert(alert: BudgetAlert) -> str:
```

## Evidence
- spending/budget.py:29
- spending/cli.py:15
- spending/parsing.py:14
- spending/storage.py:38
- spending/summary.py:16
- 21 of 23 functions
- Exceptions: spending/cli.py:86, spending/storage.py:28
