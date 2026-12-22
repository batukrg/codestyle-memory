---
id: naming-001
category: naming
title: Use camelCase for functions, variables, parameters and dict keys
confidence: 0.9
evidence_count: 62
source_repo: project-b
---
## Rule
Name every function, variable, parameter and record key in camelCase. Never use snake_case for own identifiers, even though this is Python.

## Example
```python
def countLateDays(loan, today):
    result = None
    dueDate = parseDate(loan['dueOn'])
    endDate = today
```

## Counter-example
```python
def count_late_days(loan, today):
    due_date = parse_date(loan['due_on'])
```

## Evidence
- fines.py:19
- books.py:52
- loans.py:66
- storage.py:39
- 30 functions and 32 variables in camelCase; the remaining names are single words, 0 are snake_case
