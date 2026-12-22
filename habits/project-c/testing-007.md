---
id: testing-007
category: testing
title: Make further test parameters keyword-only
confidence: 0.6
evidence_count: 5
source_repo: project-c
---
## Rule
In test functions and helpers with several parameters, put `*` after the first one, for example before `expected`.

## Example
```python
def test_parse_month__checks_format(text: str, *, expected: str | None) -> None:
```

## Evidence
- tests/test_budget.py:22
- tests/test_cli.py:19
- tests/test_parsing.py:42
- tests/test_parsing.py:56
- tests/test_summary.py:27
- 5 of 5 test functions and helpers with two or more parameters
- Exceptions: none found in all files of the scope
