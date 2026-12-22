---
id: testing-006
category: testing
title: Parametrize tests over input values
confidence: 0.7
evidence_count: 6
source_repo: project-c
---
## Rule
Test several inputs of one function with `@mark.parametrize`. Give several argument names as a tuple of strings and a single one as a string.

## Example
```python
@mark.parametrize(
    ('amount_cents', "expected"),
    [(5, '0.05'), (100, "1.00"), (123456, '1234.56')],
)
def test_format_cents__keeps_two_decimals(amount_cents: int, *, expected: str) -> None:
    assert format_cents(amount_cents) == expected
```

## Evidence
- tests/test_budget.py:13
- tests/test_parsing.py:16
- tests/test_parsing.py:24
- tests/test_parsing.py:48
- tests/test_summary.py:23
- 6 of 6 tests that check a list of inputs
- Exceptions: none found in all files of the scope
