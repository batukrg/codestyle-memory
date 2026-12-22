---
id: patterns-009
category: patterns
title: Read and write files as UTF-8 JSON in a with block
confidence: 0.3
evidence_count: 2
source_repo: project-b
---
## Rule
Open files with `open` in a `with` block and set `encoding='utf-8'`. Store data with `json.load` and `json.dump` on the open file, indented by 2.

## Example
```python
with open(filePath, encoding='utf-8') as libraryFile:
    content = json.load(libraryFile)
```

## Evidence
- storage.py:15
- storage.py:45
- 2 of 2 places that open a file in the source files
- Exceptions: none found in all 6 source files
