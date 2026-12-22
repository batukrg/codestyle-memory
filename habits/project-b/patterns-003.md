---
id: patterns-003
category: patterns
title: Build and count collections with explicit loops
confidence: 0.7
evidence_count: 8
source_repo: project-b
---
## Rule
Filter, count, sum or search a collection with a `for` loop that updates a variable set before it. Never use a comprehension, a generator expression, `sum` or `any`, and let the loop run to its end without `break` or `continue`.

## Example
```python
    for loan in listOverdueLoans(library, today):
        if loan['memberId'] == memberId:
            result = True
```

## Counter-example
```python
result = any(loan['memberId'] == memberId for loan in listOverdueLoans(library, today))
```

## Evidence
- loans.py:50
- loans.py:28
- loans.py:38
- books.py:51
- fines.py:49
- 8 of 8 places that filter, count, sum or search a collection
- Exceptions: none found in all 6 source files
