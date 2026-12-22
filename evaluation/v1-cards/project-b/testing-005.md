---
id: testing-005
category: testing
title: Test file access with a real temporary folder
confidence: 0.4
evidence_count: 2
source_repo: project-b
---
## Rule
Run file tests against real files in a `tempfile.TemporaryDirectory()` that is created in `setUp` and removed with `self.addCleanup`. Do not mock the file system.

## Example
```python
temporaryFolder = tempfile.TemporaryDirectory()
self.addCleanup(temporaryFolder.cleanup)
self.filePath = os.path.join(temporaryFolder.name, 'library.json')
```

## Counter-example
```python
with mock.patch('builtins.open'):
```

## Evidence
- tests/testStorage.py:14
- tests/testCli.py:13
- 2 of 2 test classes that use files; 0 mocks
