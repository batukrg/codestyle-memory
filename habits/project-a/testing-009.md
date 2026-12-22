---
id: testing-009
category: testing
title: Test with real objects instead of mocks
confidence: 0.9
evidence_count: 19
source_repo: project-a
---
## Rule
Test with real records and real files below `tmp_path`, and read printed output with `capsys`. Do not use mocks or `monkeypatch`.

## Example
```python
damaged_path = tmp_path / "library.json"
damaged_path.write_text(content, encoding="utf-8")
```

## Counter-example
```python
monkeypatch.setattr(Path, "read_text", lambda *_, **__: "{broken")
```

## Evidence
- conftest.py:80
- tests/test_cli.py:17
- tests/test_lending.py:36
- tests/test_storage.py:25
- tests/test_storage.py:33
- 19 of 19 tests
- Exceptions: none found by a search for mock, patch and monkeypatch in the tests
