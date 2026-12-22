---
id: formatting-007
category: formatting
title: "Put a blank line before return"
confidence: 0.8
evidence_count: 49
source_repo: tinydb
---
## Rule
Put a blank line before a return statement that follows other statements in the same block. Not needed when return is the first statement of the block. Exceptions exist in very short methods.

## Example
```python
self._tables[name] = table

return table
```

## Counter-example
```python
self._tables[name] = table
return table
```

## Evidence
- tinydb/database.py:133
- tinydb/table.py:178
- tinydb/queries.py:245
- tinydb/operations.py:23
- tinydb/utils.py:91
- 49 of 53 value returns that follow another statement
- Exceptions: tinydb/queries.py:137, tinydb/queries.py:147, tinydb/queries.py:151, tinydb/table.py:461
