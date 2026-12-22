---
id: patterns-007
category: patterns
title: "Return a nested transform function from update operations"
confidence: 0.7
evidence_count: 6
source_repo: tinydb
---
## Rule
Write an update operation as a factory: a function that takes the field and its arguments and returns a nested function `transform(doc)` that changes the document in place.

## Example
```python
def increment(field: str) -> Callable[[MutableMapping], None]:
    """
    Increment a given field in the document by 1.
    """
    def transform(doc: MutableMapping):
        doc[field] += 1

    return transform
```

## Evidence
- tinydb/operations.py:16
- tinydb/operations.py:26
- tinydb/operations.py:38
- tinydb/operations.py:48
- tinydb/operations.py:58
- 6 of 6 update operations
- Exceptions: none found in tinydb/operations.py
