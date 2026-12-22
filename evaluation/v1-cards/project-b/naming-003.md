---
id: naming-003
category: naming
title: Name functions as verb plus noun
confidence: 0.9
evidence_count: 30
source_repo: project-b
---
## Rule
Start each function name with a plain verb and follow it with the noun it works on. Use one verb per kind of job: `find` for lookups, `count` for totals, `calculate` for amounts, `parse` for text input, `format` for output text, `check` for yes/no questions, `run` for command handlers. Name yes/no functions `checkX`, not `isX` or `hasX`.

## Example
```python
def checkMemberLate(library, memberId, today):
    result = False
```

## Counter-example
```python
def isLate(library, memberId, today):
```

## Evidence
- loans.py:47
- books.py:28
- members.py:15
- fines.py:33
- cli.py:55
- 30 of 31 functions; cli.py:105 is `main`
