---
id: patterns-004
category: patterns
title: Write out additions instead of using +=
confidence: 0.6
evidence_count: 3
source_repo: project-b
---
## Rule
Update a number by writing the variable again (`result = result + 1`), never with `+=` or `-=`.

## Example
```python
result = result + loanFine
```

## Counter-example
```python
result += loanFine
```

## Evidence
- books.py:34
- fines.py:53
- loans.py:31
- 3 of 3 places that update a number
- Exceptions: none found in all 6 source files
