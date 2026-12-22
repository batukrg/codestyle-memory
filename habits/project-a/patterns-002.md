---
id: patterns-002
category: patterns
title: Write types with built-in generics and the pipe
confidence: 0.7
evidence_count: 14
source_repo: project-a
---
## Rule
Use built-in generics such as `tuple[Loan, ...]` and `dict[str, Any]`, and write optional types as `X | None`. Do not use `Optional`, `Union`, `List` or `Dict` from `typing`.

## Example
```python
returned_on: date | None = None
```

## Counter-example
```python
returned_on: Optional[date] = None
```

## Evidence
- cli.py:22
- cli.py:102
- lending.py:70
- models.py:32
- storage.py:19
- 14 of 14 generic or optional types
- Exceptions: none found in the 6 source modules
