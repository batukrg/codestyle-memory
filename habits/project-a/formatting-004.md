---
id: formatting-004
category: formatting
title: End multi-line lists of items with a trailing comma
confidence: 0.6
evidence_count: 4
source_repo: project-a
---
## Rule
When a call, import or literal is split with one item per line, put a comma after the last item and the closing bracket on its own line. Exception: a call whose only argument is a generator expression, where Python allows no comma.

## Example
```python
return Loan(
    book_id=record["book_id"],
    member_id=record["member_id"],
    due_on=date.fromisoformat(record["due_on"]),
    returned_on=_parse_optional_date(record["returned_on"]),
)
```

## Evidence
- cli.py:16
- cli.py:71
- storage.py:24
- storage.py:32
- 4 of 4 constructs split with one item per line
- Exceptions: none found in the 6 source modules
