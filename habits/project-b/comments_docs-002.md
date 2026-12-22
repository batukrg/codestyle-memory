---
id: comments_docs-002
category: comments_docs
title: Write comments as one lowercase English line without a period
confidence: 0.9
evidence_count: 37
source_repo: project-b
---
## Rule
Write each comment in English on a line of its own above the code, starting in lowercase and without a final period. Do not add comments at the end of a code line.

## Example
```python
# write next to the target first so a crash cannot damage it
try:
```

## Counter-example
```python
result = filePath  # Return the path.
```

## Evidence
- storage.py:41
- loans.py:37
- fines.py:26
- cli.py:27
- members.py:3
- 37 of 37 comments
