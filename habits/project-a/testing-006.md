---
id: testing-006
category: testing
title: Parametrize tests over several inputs
confidence: 0.5
evidence_count: 4
source_repo: project-a
---
## Rule
Usually cover several inputs of the same behaviour with `@pytest.mark.parametrize`. Exception: a round trip over two libraries that come from a fixture uses a loop.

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
- 4 of 5 tests that repeat the same check for several inputs
- Exceptions: tests/test_storage.py:24
