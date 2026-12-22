---
id: testing-004
category: testing
title: Capture stdout and check both None and the printed error
confidence: 0.9
evidence_count: 13
source_repo: project-b
---
## Rule
Test a failure by running it inside `contextlib.redirect_stdout(io.StringIO()) as printedText`, asserting that the result is `None`, and then asserting on the text of the message.

## Example
```python
with contextlib.redirect_stdout(io.StringIO()) as printedText:
    self.assertIsNone(books.findBook(self.library, 'b9'))
self.assertIn('book b9 does not exist', printedText.getvalue())
```

## Counter-example
```python
with self.assertRaises(KeyError):
    books.findBook(self.library, 'b9')
```

## Evidence
- tests/testBooks.py:32
- tests/testFines.py:33
- tests/testLoans.py:29
- tests/testMembers.py:26
- tests/testStorage.py:44
- 13 of 13 failure checks; 0 `assertRaises`
