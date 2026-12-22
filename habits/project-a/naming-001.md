---
id: naming-001
category: naming
title: Name functions in snake_case starting with a verb
confidence: 0.8
evidence_count: 29
source_repo: project-a
---
## Rule
Name functions in snake_case and start with a verb that says what they do (`add_`, `get_`, `count_`, `calculate_`, `parse_`, `is_`, `has_`). Exception: the entry point `main`.

## Example
```python
def count_available(library: Library, book: Book) -> int:
```

## Evidence
- catalog.py:40
- lending.py:83
- lending.py:97
- storage.py:36
- cli.py:22
- 29 of 30 source functions
- Exceptions: cli.py:102 (`main`)
