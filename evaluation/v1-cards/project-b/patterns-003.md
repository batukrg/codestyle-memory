---
id: patterns-003
category: patterns
title: Build values with plain for loops instead of comprehensions
confidence: 0.9
evidence_count: 8
source_repo: project-b
---
## Rule
Collect, count, search and sum with an explicit `for` loop that updates a variable set before the loop. Do not use comprehensions, generator expressions, `sum` or `any`.

## Example
```python
result = []
# keep the open loans that are at least one day late
for loan in library['loans']:
    if loan['returnedOn'] is None:
        lateDays = fines.countLateDays(loan, today)
        if lateDays is not None:
            if lateDays > 0:
                result.append(loan)
```

## Counter-example
```python
result = [loan for loan in library['loans'] if loan['returnedOn'] is None]
```

## Evidence
- loans.py:38
- loans.py:50
- loans.py:28
- books.py:51
- fines.py:49
- 8 of 8 loops or expressions that build a value from a collection; 0 comprehensions
