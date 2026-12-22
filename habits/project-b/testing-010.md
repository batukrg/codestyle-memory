---
id: testing-010
category: testing
title: Use a temporary directory with addCleanup for file tests
confidence: 0.3
evidence_count: 2
source_repo: project-b
---
## Rule
In `setUp`, create a `tempfile.TemporaryDirectory()` for tests that use files and register its `cleanup` with `self.addCleanup` instead of writing a `tearDown`.

## Example
```python
temporaryFolder = tempfile.TemporaryDirectory()
self.addCleanup(temporaryFolder.cleanup)
```

## Evidence
- tests/testCli.py:13
- tests/testStorage.py:14
- 2 of 2 test classes that use files
- Exceptions: none found in all 6 test files
