---
id: testing-008
category: testing
title: Test file access with real files in tmp_path
confidence: 0.7
evidence_count: 11
source_repo: project-c
---
## Rule
Test code that reads or writes files with real files below the pytest fixture `tmp_path`. Do not mock file access.

## Example
```python
def test_load_limits__rejects_bad_limit(tmp_path: Path) -> None:
    path = tmp_path / "budgets.csv"
    path.write_text('category,limit\nfood,lots\n')
    assert load_limits(path) == (None, 'invalid amount: lots')
```

## Evidence
- tests/test_cli.py:15
- tests/test_storage.py:12
- tests/test_storage.py:29
- tests/test_storage.py:43
- tests/test_storage.py:51
- 11 of 11 tests that involve files
- Exceptions: none found in all files of the scope
