---
id: patterns-004
category: patterns
title: Write increments out in full
confidence: 0.9
evidence_count: 3
source_repo: project-b
---
## Rule
Write `result = result + value` instead of the augmented form `result += value`.

## Example
```python
result = result + loanFine
```

## Counter-example
```python
result += loanFine
```

## Evidence
- fines.py:53
- books.py:34
- loans.py:31
- 3 of 3 increments; 0 augmented assignments
