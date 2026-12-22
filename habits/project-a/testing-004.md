---
id: testing-004
category: testing
title: Parametrize tests that repeat one check over several inputs
confidence: 0.8
evidence_count: 4
source_repo: project-a
---
## Rule
Use `@pytest.mark.parametrize` with descriptive argument names when one check applies to several inputs, instead of a loop or copied tests.

## Example
```python
@pytest.mark.parametrize("content", ["{broken", "[]", "{}"])
def test_load_rejects_damaged_file(tmp_path: Path, content: str) -> None:
```

## Evidence
- tests/test_catalog.py:24
- tests/test_cli.py:25
- tests/test_lending.py:59
- tests/test_storage.py:29
- 4 of 5 tests that run one check over several inputs; tests/test_storage.py:24 loops instead
