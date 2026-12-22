---
id: naming-007
category: naming
title: Use full words for loop variables
confidence: 0.7
evidence_count: 10
source_repo: project-b
---
## Rule
Name a loop variable with the full singular word for the item (`loan`, `book`, `argumentName`), never with a single letter or an abbreviation.

## Example
```python
for loan in library['loans']:
```

## Counter-example
```python
for l in library['loans']:
```

## Evidence
- books.py:31
- books.py:51
- cli.py:28
- cli.py:30
- loans.py:96
- 10 of 10 for loops in the source files
- Exceptions: none found in all 6 source files
