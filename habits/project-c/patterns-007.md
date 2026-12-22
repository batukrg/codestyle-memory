---
id: patterns-007
category: patterns
title: Read and write CSV with plain rows
confidence: 0.3
evidence_count: 2
source_repo: project-c
---
## Rule
Read and write CSV with `csv.reader` and `csv.writer` and lists of fields, not with `DictReader` or `DictWriter`. Open the file with an explicit encoding and `newline=""`.

## Example
```python
with path.open(encoding=ENCODING, newline="") as file:
    return list(reader(file))[1:], None
```

## Evidence
- spending/storage.py:22
- spending/storage.py:67
- 2 of 2 places that read or write CSV
- Exceptions: none found in all files of the scope
