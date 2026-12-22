---
id: error_handling-004
category: error_handling
title: Report domain errors once in main
confidence: 0.4
evidence_count: 1
source_repo: project-a
---
## Rule
Catch the project's base exception only in `main`, print it as `Error: ...` to stderr and return exit code 1. Let all other functions propagate it.

## Example
```python
    except LibraryError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
```

## Evidence
- cli.py:116
- 1 of 1 entry points; no other function catches the base exception
