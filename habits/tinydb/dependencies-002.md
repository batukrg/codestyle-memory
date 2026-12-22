---
id: dependencies-002
category: dependencies
title: "Take abstract collection types from collections.abc"
confidence: 0.7
evidence_count: 6
source_repo: tinydb
---
## Rule
Always import Callable, Iterable, Iterator, Mapping and similar types from `collections.abc`, never from `typing`.

## Example
```python
from collections.abc import Callable, MutableMapping
from typing import Any, Union
```

## Counter-example
```python
from typing import Any, Callable, MutableMapping, Union
```

## Evidence
- tinydb/operations.py:12
- tinydb/queries.py:20
- tinydb/table.py:6
- tinydb/database.py:5
- tinydb/utils.py:6
- 6 of 6 modules that import such types
- Exceptions: none found in all tinydb/*.py files
