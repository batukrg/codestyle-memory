---
id: structure-007
category: structure
title: Keep functions within about 20 lines
confidence: 0.9
evidence_count: 23
source_repo: project-c
---
## Rule
Keep a function short, at most 21 lines with signature and docstring, and move further steps into a helper function.

## Example
```python
def run_summary(args: Namespace) -> tuple[list[str] | None, str | None]:
    """Show the totals of a month"""
    month, error = parse_month(args.month)
    if error is not None:
        return None, error
    return report_month(args, month=month)
```

## Evidence
- spending/storage.py:38
- spending/cli.py:65
- spending/cli.py:31
- spending/parsing.py:53
- spending/summary.py:11
- 23 of 23 functions; the average is 11 lines
- Exceptions: none found in all files of the scope
