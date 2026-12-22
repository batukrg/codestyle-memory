---
id: testing-008
category: testing
title: Mirror each module with one test file
confidence: 0.6
evidence_count: 4
source_repo: project-a
---
## Rule
Put the tests of a module with behaviour into `tests/test_<module>.py`. Modules that only declare records or exceptions get no test file of their own.

## Example
```python
"""Tests of the library file."""
```

## Evidence
- tests/test_catalog.py:1
- tests/test_cli.py:1
- tests/test_lending.py:1
- tests/test_storage.py:1
- 4 of 4 modules with functions
- Exceptions: none found in the 6 source modules
