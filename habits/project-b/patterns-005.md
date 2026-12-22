---
id: patterns-005
category: patterns
title: Handle commands with run functions in a dictionary
confidence: 0.7
evidence_count: 7
source_repo: project-b
---
## Rule
Write one function `run<Command>` for each command, all with the same parameters `(library, options, today)`, and choose it through a dictionary from command name to function instead of an `if`/`elif` chain.

## Example
```python
commandRunners = {
    'add-book': runAddBook,
    'add-member': runAddMember,
```

## Evidence
- cli.py:35
- cli.py:55
- cli.py:73
- cli.py:95
- cli.py:113
- 7 of 7 commands of the command-line program
- Exceptions: none found in all 6 source files
