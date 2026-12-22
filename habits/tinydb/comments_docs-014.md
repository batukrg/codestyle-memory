---
id: comments_docs-014
category: comments_docs
title: "Refer to project issues by number in comments"
confidence: 0.7
evidence_count: 13
source_repo: tinydb
---
## Rule
When code exists because of a reported bug, name the issue in the comment as `#<number>`, not as a URL. This is about issues of the project itself.

## Example
```python
# Include flags in the hash so queries that differ only by flags do not
# share a Table query-cache entry (see issue #637).
```

## Evidence
- tinydb/queries.py:389
- tinydb/table.py:113
- tinydb/table.py:498
- tinydb/table.py:863
- tinydb/queries.py:30
- 13 of 13 references to project issues in the package
- Exceptions: none found in all tinydb/*.py files
