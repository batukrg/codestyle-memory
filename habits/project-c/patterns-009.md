---
id: patterns-009
category: patterns
title: Print and exit only in the script block
confidence: 0.3
evidence_count: 1
source_repo: project-c
---
## Rule
Let `main` take the argument list and return the output and error. Print the output and call `exit` only below `if __name__ == "__main__":`.

## Example
```python
if __name__ == "__main__":
    output, error = main(argv[1:])
    if error is None:
        print(output)
    exit(error)
```

## Evidence
- spending/cli.py:95
- 1 of 1 entry points
- Exceptions: none found in all files of the scope
