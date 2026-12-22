---
id: patterns-004
category: patterns
title: Build results with generator expressions
confidence: 0.9
evidence_count: 12
source_repo: project-a
---
## Rule
Pass a generator expression directly to `tuple`, `any`, `sum` or `str.join` to build or check collections, instead of filling a list in a loop.

## Example
```python
    return tuple(loan for loan in library.loans if is_overdue(loan, today))
```

## Counter-example
```python
    overdue = []
    for loan in library.loans:
        if is_overdue(loan, today):
            overdue.append(loan)
    return overdue
```

## Evidence
- catalog.py:24
- cli.py:52
- lending.py:80
- lending.py:128
- storage.py:30
- 12 of 14 comprehensions; lending.py:52 and lending.py:93 use a list because they need its length; no append loops
