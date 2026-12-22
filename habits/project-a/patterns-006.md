---
id: patterns-006
category: patterns
title: Annotate every signature with modern type syntax
confidence: 0.9
evidence_count: 87
source_repo: project-a
---
## Rule
Annotate all parameters and return types, including `-> None` and private functions. Use built-in generics and unions (`tuple[Loan, ...]`, `date | None`) instead of `typing.Tuple` or `Optional`.

## Example
```python
def _parse_optional_date(text: str | None) -> date | None:
```

## Counter-example
```python
def _parse_optional_date(text: Optional[str]):
```

## Evidence
- catalog.py:9
- cli.py:80
- lending.py:70
- storage.py:13
- models.py:32
- 87 of 87 (57 parameters, 30 return types); no Optional, Union, List or Tuple from typing
