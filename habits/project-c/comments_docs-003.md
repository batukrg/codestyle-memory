---
id: comments_docs-003
category: comments_docs
title: Describe modules with a noun phrase
confidence: 0.7
evidence_count: 6
source_repo: project-c
---
## Rule
Write a module docstring as a noun phrase that names the content of the module, not as a sentence.

## Example
```python
"""CSV files for expenses and budgets"""
```

## Evidence
- spending/budget.py:1
- spending/cli.py:1
- spending/models.py:1
- spending/parsing.py:1
- spending/summary.py:1
- 6 of 6 module docstrings
- Exceptions: none found in all files of the scope
