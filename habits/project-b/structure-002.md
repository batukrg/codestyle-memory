---
id: structure-002
category: structure
title: Nest positive conditions and put the success path innermost
confidence: 0.8
evidence_count: 13
source_repo: project-b
---
## Rule
Check one condition per `if` and nest the next `if` inside it, so the success path is the innermost block. Put the error for each condition in the matching `else`. Do not invert conditions into guard clauses. Joining closely related checks with `and` is acceptable.

## Example
```python
if copies >= 1:
    if bookId not in library['books']:
        result = {'bookId': bookId, 'title': title, 'author': author, 'copies': copies}
        library['books'][bookId] = result
    else:
        print('Error: book %s already exists' % bookId)
else:
    print('Error: book %s needs at least one copy' % bookId)
```

## Counter-example
```python
if copies < 1:
    print('Error: book %s needs at least one copy' % bookId)
    return None
```

## Evidence
- books.py:5
- loans.py:63
- loans.py:64
- fines.py:27
- cli.py:114
- 13 `if` blocks inside functions contain only another `if`; 4 conditions join checks with `and` instead (books.py:4, loans.py:15, loans.py:62, members.py:4)
