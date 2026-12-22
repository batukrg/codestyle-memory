---
id: testing-009
category: testing
title: Import names directly from pytest
confidence: 0.6
evidence_count: 4
source_repo: project-c
---
## Rule
Import `mark` or `fixture` with `from pytest import ...` and use them without the `pytest.` prefix.

## Example
```python
from pytest import fixture
```

## Counter-example
```python
import pytest
```

## Evidence
- tests/test_budget.py:1
- tests/test_cli.py:4
- tests/test_parsing.py:4
- tests/test_summary.py:4
- 4 of 4 imports of pytest
- Exceptions: none found in all files of the scope
