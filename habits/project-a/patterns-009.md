---
id: patterns-009
category: patterns
title: Handle files with pathlib
confidence: 0.7
evidence_count: 7
source_repo: project-a
---
## Rule
Represent paths as `pathlib.Path` and use its methods (`exists`, `with_name`, `mkdir`, `read_text`, `write_text`, `replace`). Pass `encoding="utf-8"` when reading or writing text. Do not use `os.path` or `open`.

## Example
```python
temporary_path.write_text(content, encoding="utf-8")
```

## Counter-example
```python
with open(path, "w") as file:
    file.write(content)
```

## Evidence
- cli.py:112
- storage.py:48
- storage.py:51
- storage.py:67
- storage.py:70
- 7 of 7 path and file operations; 2 of 2 text reads and writes name the encoding
- Exceptions: none found in the 6 source modules
