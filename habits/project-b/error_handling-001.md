---
id: error_handling-001
category: error_handling
title: Report failures with a printed Error message instead of raising
confidence: 0.9
evidence_count: 15
source_repo: project-b
---
## Rule
Report a failure where it is detected with `print('Error: ...')`. Do not raise exceptions, define exception classes or use `logging`. Start the message with `Error: `, continue in lowercase and leave out the final period. Include the value that caused the problem.

## Example
```python
else:
    print('Error: member %s already exists' % memberId)
```

## Counter-example
```python
raise ValueError(f"Member {memberId} already exists.")
```

## Evidence
- members.py:9
- books.py:12
- loans.py:21
- fines.py:15
- storage.py:50
- 15 of 15 reported failures; 0 `raise` statements; 13 of 15 messages include the value (not books.py:14 and members.py:11)
