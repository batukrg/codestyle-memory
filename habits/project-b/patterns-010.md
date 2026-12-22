---
id: patterns-010
category: patterns
title: Parse the command line with argparse subcommands
confidence: 0.3
evidence_count: 1
source_repo: project-b
---
## Rule
Parse command-line arguments with `argparse` and one subparser per command, not by reading `sys.argv` by hand. Take the positional arguments of each command from a dictionary.

## Example
```python
subParsers = result.add_subparsers(dest='command', required=True)
```

## Evidence
- cli.py:26
- 1 of 1 command-line programs
- Exceptions: none found in all 6 source files
