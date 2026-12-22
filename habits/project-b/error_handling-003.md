---
id: error_handling-003
category: error_handling
title: Report failed checks in the else branch
confidence: 0.6
evidence_count: 8
source_repo: project-b
---
## Rule
Put the successful path into the `if` blocks and print the error of each check in its matching `else` branch. Exception: a search loop reports after the loop that nothing matched.

## Example
```python
        if memberId not in library['members']:
            result = {'memberId': memberId, 'name': name}
            library['members'][memberId] = result
        else:
            print('Error: member %s already exists' % memberId)
```

## Counter-example
```python
        if memberId in library['members']:
            print('Error: member %s already exists' % memberId)
            return None
```

## Evidence
- members.py:9
- members.py:11
- books.py:12
- loans.py:77
- loans.py:79
- 8 of 9 error messages about a failed check
- Exceptions: loans.py:21
