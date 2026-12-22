---
id: patterns-004
category: patterns
title: "Transform collections with comprehensions"
confidence: 0.9
evidence_count: 19
source_repo: tinydb
---
## Rule
Transform and filter collections with comprehensions or generator expressions, never with `map()` or `filter()`.

## Example
```python
docs = [
    self.document_class(doc, self.document_id_class(doc_id))
    for doc_id, doc in self._read_table().items()
    if cond(doc)
]
```

## Evidence
- tinydb/table.py:273
- tinydb/table.py:384
- tinydb/table.py:881
- tinydb/utils.py:159
- tinydb/queries.py:435
- 19 of 19 places that use a comprehension, generator expression, map() or filter()
- Exceptions: none found in all tinydb/*.py files
