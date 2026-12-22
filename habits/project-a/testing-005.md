---
id: testing-005
category: testing
title: Test with plain functions and real objects
confidence: 0.9
evidence_count: 19
source_repo: project-a
---
## Rule
Write tests as module-level functions, without test classes and without mocks. Use real domain objects, and pytest's `tmp_path` and `capsys` for files and output.

## Example
```python
    assert main([file_option, "books"]) == 0
    assert "0/1 available" in capsys.readouterr().out
```

## Counter-example
```python
class TestCli:
    @patch("cli.load_library")
    def test_books(self, load_library_mock): ...
```

## Evidence
- tests/test_catalog.py:10
- tests/test_cli.py:10
- tests/test_lending.py:23
- tests/test_storage.py:30
- 19 of 19 tests; no test class, mock or monkeypatch
