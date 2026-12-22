---
id: patterns-002
category: patterns
title: Read dictionary values with square brackets
confidence: 0.9
evidence_count: 43
source_repo: project-b
---
## Rule
Read dictionary values with square brackets, never with `.get()`. If a key given by the user may be missing, catch the `KeyError`.

## Example
```python
    try:
        result = library['books'][bookId]
    except KeyError:
```

## Counter-example
```python
result = library['books'].get(bookId)
```

## Evidence
- books.py:22
- members.py:19
- fines.py:21
- cli.py:42
- storage.py:18
- 43 of 43 reads of a dictionary value by a fixed key
- Exceptions: none found in all 6 source files
