---
id: error_handling-006
category: error_handling
title: Handle project errors once in main
confidence: 0.3
evidence_count: 1
source_repo: project-a
---
## Rule
Let project exceptions rise to `main`. Catch the base exception there, print `Error: <message>` to stderr and return exit code 1.

## Example
```python
except LibraryError as error:
    print(f"Error: {error}", file=sys.stderr)
    return 1
```

## Evidence
- cli.py:116
- 1 of 1 handler of project exceptions
- Exceptions: none found in the 6 source modules
