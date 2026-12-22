---
id: patterns-011
category: patterns
title: Join output lines from a generator
confidence: 0.3
evidence_count: 2
source_repo: project-a
---
## Rule
Build multi-line output with `"\n".join(...)` over a generator of f-strings and return the text. Leave printing to the caller.

## Example
```python
return "\n".join(
    f"{loan.member_id} holds {loan.book_id}, due {loan.due_on}, "
    f"fine {calculate_fine(loan, today)}"
    for loan in loans
)
```

## Counter-example
```python
for loan in loans:
    print(loan.member_id, loan.book_id)
```

## Evidence
- cli.py:41
- cli.py:52
- 2 of 2 places that build multi-line text
- Exceptions: none found in the 6 source modules
