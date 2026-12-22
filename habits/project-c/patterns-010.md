---
id: patterns-010
category: patterns
title: Parse the command line with argparse subcommands
confidence: 0.3
evidence_count: 1
source_repo: project-c
---
## Rule
Build the command line in a `build_parser` function with `ArgumentParser` and one subparser per command.

## Example
```python
commands = parser.add_subparsers(dest='command', required=True)
add = commands.add_parser("add")
```

## Evidence
- spending/cli.py:65
- 1 of 1 command line interfaces
- Exceptions: none found in all files of the scope
