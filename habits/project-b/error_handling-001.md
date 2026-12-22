---
id: error_handling-001
category: error_handling
title: Report errors with print and return None
confidence: 0.9
evidence_count: 15
source_repo: project-b
---
## Rule
Report a failure with `print` and a message that starts with `Error: `, then let the function return `None`. Never raise an exception or use `logging`. The message goes on in lowercase, has no period and names the value that caused the problem, if there is one.

## Example
```python
    except KeyError:
        print('Error: member %s does not exist' % memberId)
    return result
```

## Counter-example
```python
    except KeyError:
        raise ValueError(f'Member {memberId} does not exist.')
```

## Evidence
- members.py:21
- books.py:10
- fines.py:15
- loans.py:75
- storage.py:23
- 15 of 15 places that report a failure
- Exceptions: none found in all 6 source files
