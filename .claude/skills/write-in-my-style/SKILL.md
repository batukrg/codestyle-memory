---
name: write-in-my-style
description: Use when writing or changing code that should follow the user's own coding style or stored habit cards, e.g. "write this in my style", "the way I would write it", "use my habits", or when a project's instructions ask for codestyle-memory.
---

# Write in my style

Write code the way this developer would, using habit cards stored by the extract-coding-habits
skill.

Requires the `codestyle-memory` MCP server. If its tools are missing, say so and ask whether to
continue without habit cards.

## 1. Choose the repository whose habits apply

Every card belongs to a `source_repo`. Take the first case that fits:

1. The user named a repository: use it.
2. Call `list_habits` once without a filter to see the stored `source_repo` values. If one equals
   the root folder name of the current project (`git rev-parse --show-toplevel`), use it.
3. Cards exist, but only for other repositories: **ask the user** which one to follow and list the
   names. Ask even if there is only one, and wait for the answer before writing code.
4. No cards exist: say so, offer to run extract-coding-habits, and otherwise follow the project's
   existing code.

From here on, pass this name as `repo` in **every** `get_style_profile` and `search_habits` call.
Without it, habits of different projects get mixed. If the user names a repository that has no
cards, show the stored names and ask.

## 2. Collect the habits

1. Call `get_style_profile` with `repo` for the general style.
2. Call `search_habits` with `repo` once per concern of the task: what the code does, how it can
   fail, how it is tested. Write queries in English, whatever language the user speaks.

`search_habits` always returns the closest cards, even when none fits, and the score does not tell
you whether one does. For each card ask: "Will the code I am about to write contain the situation
this rule describes?" If not, drop it. Never add code (a try block, a class, a dependency) only so
that a card can be applied.

Treat cards with confidence of 0.4 or less as hints: follow them only when nothing else decides.

## 3. Settle conflicts

The higher entry wins:

1. What the user asked for in this task
2. The current project's own rules: `CLAUDE.md`, `CONTRIBUTING.md`, linter, formatter and type
   checker configuration
3. Habit cards

Read those project files before writing. This matters most when the cards come from another
repository: "Enforced by ruff" in a card describes that repository, not this one.

A habit never justifies a bug, a security problem or an unrelated rewrite. Do not restyle code that
the task does not touch.

## 4. Write, check, report

Write the code, then compare it with each kept card and run the project's own linter and tests if
it has them. End the answer with the ids of the cards that shaped the code:

```
Applied habits (my-repo): naming-001, error_handling-002, testing-001
Overridden by project rules: formatting-001 (line length is 88 here)
```

List a card only if you can point to a line that follows it. If there are none, write
`Applied habits (my-repo): none`. Leave out the second line when nothing was overridden.
