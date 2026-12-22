---
id: comments_docs-010
category: comments_docs
title: "Put comments on their own line above the code"
confidence: 0.8
evidence_count: 162
source_repo: tinydb
---
## Rule
Write explanatory comments on their own line directly above the statements they describe, usually not at the end of a code line. Tool pragmas such as `# type: ignore` stay inline.

## Example
```python
# Remove the table from the data dict
del data[name]
```

## Counter-example
```python
del data[name]  # Remove the table from the data dict
```

## Evidence
- tinydb/database.py:198
- tinydb/storages.py:146
- tinydb/table.py:886
- tinydb/middlewares.py:112
- tinydb/queries.py:267
- 162 of 163 explanatory comments in the package
- Exceptions: tinydb/storages.py:116
