---
id: testing-004
category: testing
title: Put shared fixtures into the root conftest
confidence: 0.7
evidence_count: 6
source_repo: project-a
---
## Rule
Define fixtures in `conftest.py` in the project root. Name each after the object it provides (`book`, `lent_library`), and give it a Google-style docstring that begins with "Provide".

## Example
```python
@pytest.fixture
def member() -> Member:
    """Provide a member.

    Returns:
        The member.
    """
    return Member("m1", "Ada")
```

## Evidence
- conftest.py:13
- conftest.py:23
- conftest.py:33
- conftest.py:57
- conftest.py:71
- 6 of 6 fixtures
- Exceptions: none found in conftest.py and the 4 test modules
