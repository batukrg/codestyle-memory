---
id: testing-006
category: testing
title: Capture printed messages with redirect_stdout
confidence: 0.7
evidence_count: 14
source_repo: project-b
---
## Rule
Capture printed output with `contextlib.redirect_stdout(io.StringIO()) as printedText`, then check `printedText.getvalue()` after the `with` block. Never patch `print` or `sys.stdout`.

## Example
```python
with contextlib.redirect_stdout(io.StringIO()) as printedText:
    self.assertIsNone(members.findMember(self.library, 'm9'))
self.assertIn('member m9 does not exist', printedText.getvalue())
```

## Evidence
- tests/testMembers.py:26
- tests/testBooks.py:32
- tests/testCli.py:34
- tests/testFines.py:33
- tests/testStorage.py:44
- 14 of 14 tests that check printed output
- Exceptions: none found in all 6 test files
