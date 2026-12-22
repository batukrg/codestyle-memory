---
id: testing-003
category: testing
title: Share typed noun-named fixtures through conftest.py
confidence: 0.9
evidence_count: 6
source_repo: project-a
---
## Rule
Define fixtures in a root `conftest.py`, not in test modules. Name each after the object it provides, annotate its return type, start its docstring with "Provide", and build larger fixtures from smaller ones.

## Example
```python
@pytest.fixture
def lent_library(library: Library, today: date) -> Library:
    """Provide a library whose only book is lent to the first member.
```

## Counter-example
```python
@pytest.fixture
def setup_library():
    ...
```

## Evidence
- conftest.py:13
- conftest.py:23
- conftest.py:43
- conftest.py:57
- conftest.py:71
- 6 of 6 fixtures; none is defined in a test module
