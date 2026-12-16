---
id: error_handling-002
category: error_handling
title: Catch specific exceptions only
confidence: 0.3
evidence_count: 2
source_repo: my-repo
---
## Kural
Only specific exception types are caught; bare except is never used.

## ÖRNEK
```python
try:
    config = read_config(path)
except FileNotFoundError:
    config = DEFAULT_CONFIG
```

## Ters örnek
```python
try:
    config = read_config(path)
except:
    config = DEFAULT_CONFIG
```
