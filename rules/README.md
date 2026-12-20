# Report writing rules

These rules govern how the Specialized Project report is written. They apply to **every team member and every AI agent**. They are **mandatory**: a pull request that breaks a rule is not merged until it is fixed.

The words **MUST**, **MUST NOT** and **SHOULD** are used as follows: *MUST / MUST NOT* is a hard requirement; *SHOULD* is the default, and any deviation needs a reason stated in the pull request.

| File | Covers |
|---|---|
| [`00-sources-of-truth.md`](00-sources-of-truth.md) | Required repositories and documents; how to use sources; no inference; handling conflicts |
| [`01-structure.md`](01-structure.md) | Department template, length (50–150 pages), main body vs. appendices, group vs. individual content, content quality |
| [`02-writing-style.md`](02-writing-style.md) | Language, tone, wording, concision |
| [`03-latex-conventions.md`](03-latex-conventions.md) | Files, labels, figures, tables (caption above), appendices, code |
| [`04-bilingual.md`](04-bilingual.md) | Writing the Vietnamese and English versions together, in sync |
| [`05-references.md`](05-references.md) | Numbered (IEEE) citations and references, AI assistance disclosure |
| [`06-terminology.md`](06-terminology.md) | Standard Vietnamese–English terms |
| [`07-git-workflow.md`](07-git-workflow.md) | Branch per chapter, pull requests, review and merge |
| [`08-review-checklist.md`](08-review-checklist.md) | Checklist to pass before opening and before approving a pull request |

## Order of precedence

1. Direct instructions from the supervisor or the committee.
2. The department report template (see `01-structure.md`).
3. The rule files in this folder.
4. General notes in `AGENTS.md` and `README.md`.

## Changing a rule

- Rules change only through a pull request that edits this folder, approved by the team.
- When a rule changes, sections already written MUST be brought in line with it.
- Places marked **`> TODO`** are decisions the team has not made yet.
