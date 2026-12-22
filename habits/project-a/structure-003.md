---
id: structure-003
category: structure
title: Keep input and output out of the domain modules
confidence: 0.6
evidence_count: 4
source_repo: project-a
---
## Rule
Access files only in the storage module and print only in the command line module. Modules with records, errors and business rules work on values they receive and return.

## Example
```python
options = _build_parser().parse_args(arguments)
path = Path(options.file)
try:
    library, message = _run_command(load_library(path), options, _parse_date(options.date))
    save_library(library, path)
```

## Evidence
- catalog.py:61
- lending.py:159
- models.py:36
- errors.py:4
- 4 of 4 modules other than `storage` and `cli`
- Exceptions: none found in the 6 source modules
