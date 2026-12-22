---
id: structure-004
category: structure
title: Nest conditions instead of joining them
confidence: 0.5
evidence_count: 14
source_repo: project-b
---
## Rule
Usually check conditions that depend on each other in nested `if` blocks, each stating the condition for going on, instead of joining them with `and` or leaving early. Exception: closely related checks, such as several empty values or the fields that identify one record, are joined with `and`.

## Example
```python
if loan['memberId'] == memberId:
    if loan['returnedOn'] is None:
        result = result + 1
```

## Counter-example
```python
if loan['memberId'] == memberId and loan['returnedOn'] is None:
    result = result + 1
```

## Evidence
- loans.py:29
- books.py:32
- fines.py:27
- cli.py:114
- loans.py:63
- 14 of 18 places where one condition directly depends on another (nested `if` versus `and`)
- Exceptions: books.py:4, loans.py:15, loans.py:62, members.py:4
