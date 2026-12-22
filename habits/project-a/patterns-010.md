---
id: patterns-010
category: patterns
title: Work with date objects and ISO text
confidence: 0.6
evidence_count: 5
source_repo: project-a
---
## Rule
Use `date` and `timedelta` objects for calendar dates and parse text with `date.fromisoformat`. Do not use `strptime`, timestamps or date strings in calculations.

## Example
```python
loan = Loan(book_id, member_id, due_on=today + timedelta(days=LOAN_DAYS))
```

## Counter-example
```python
due_on = datetime.strptime(text, "%Y-%m-%d")
```

## Evidence
- cli.py:24
- cli.py:26
- lending.py:158
- storage.py:16
- storage.py:23
- 5 of 5 places that create or parse a date
- Exceptions: none found in the 6 source modules
