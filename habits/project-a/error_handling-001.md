---
id: error_handling-001
category: error_handling
title: Chain low-level errors into a domain exception
confidence: 0.9
evidence_count: 4
source_repo: project-a
---
## Rule
Catch the specific built-in errors where they occur, name the caught exception `error`, and re-raise it as the project's own exception with `from error`. Never use a bare `except` or `except Exception`.

## Example
```python
    try:
        return int(text)
    except ValueError as error:
        raise InvalidValueError(f"{text} is not a valid number of copies") from error
```

## Counter-example
```python
    except Exception:
        raise InvalidValueError("bad number")
```

## Evidence
- cli.py:28
- cli.py:35
- storage.py:53
- storage.py:73
- 4 of 4 handlers that re-raise; all 5 handlers catch specific types and use the name `error`
