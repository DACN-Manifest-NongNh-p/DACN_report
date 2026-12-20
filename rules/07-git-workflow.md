# 07. Git workflow

Repository: [`DACN-Manifest-NongNh-p/DACN_report`](https://github.com/DACN-Manifest-NongNh-p/DACN_report).

## Branches

- `main` is the reviewed, always-buildable version of the report. Nobody commits to `main` directly; changes reach it **only through a pull request (PR)**.
- Each piece of work has its own branch, created from the latest `main`:

| Work | Branch name | Example |
|---|---|---|
| Writing or revising a chapter | `chapter/<N>-<short-name>` | `chapter/4-proposed-system` |
| A single section, when a chapter is split between members | `chapter/<N>.<M>-<short-name>` | `chapter/5.3-design` |
| Front matter, plan, appendices | `part/<short-name>` | `part/capstone-plan` |
| Report frame (`common/`, `lang/`, build) | `frame/<short-name>` | `frame/numbered-references` |
| Rules | `rules/<short-name>` | `rules/table-style` |
| Small fixes | `fix/<short-name>` | `fix/chapter-2-typos` |

- One branch covers **one chapter (or one section)**, in **both languages**.
- Keep branches short-lived. Update a long-running branch with the latest `main` (`git merge origin/main` or `git rebase origin/main`) at least once before opening the PR.

```powershell
git switch main
git pull
git switch -c chapter/4-proposed-system
```

## Commits

- Small, focused commits with an imperative summary prefixed by the scope:

  ```
  ch4: write business context (4.1)
  ch4: translate 4.1 to English
  frame: place table captions above tables
  ```

- MUST NOT commit secrets, personal data or files outside the report.

## Pull requests

**Before opening a PR**, the author MUST:

1. Update the branch with the latest `main`.
2. Run `latexmk` (both versions build without errors or overfull warnings).
3. Run `python tools/check_sync.py` (passes).
4. Go through `08-review-checklist.md`.
5. Commit the rebuilt `build/main_vi.pdf` and `build/main_en.pdf`.

**PR title:** `[Ch4] Proposed system: business context and requirements` (scope in brackets: `[Ch1]`…`[Ch8]`, `[Front]`, `[Plan]`, `[Appendix]`, `[Frame]`, `[Rules]`).

**PR description** MUST include:

- The sections changed (by number) and their type (group / individual) and owner.
- The sources of truth used (S1–S4, with files or headings).
- Any new external source added, and who approved it.
- Any conflict between sources and the decision taken.
- Open questions and remaining `% TODO`s.

## Review and merge

- Every PR needs the **approval of at least one other team member**. Group content (chapters or sections marked `group`) SHOULD be approved by all members.
- The reviewer checks the PR against `08-review-checklist.md` and reads both language versions.
- Merge with **squash merge**, then delete the branch.
- The author resolves review comments; the reviewer resolves the conversation.

## Conflicts in the built PDFs

`build/main_vi.pdf` and `build/main_en.pdf` conflict on almost every merge. MUST NOT merge them by hand: take any version, **rebuild with `latexmk`**, and commit the rebuilt files.
