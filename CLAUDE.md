# CLAUDE.md

The shared instructions for all AI agents are in `AGENTS.md`, imported below. The mandatory writing rules are in `rules/`.

@AGENTS.md

## Claude Code specifics

- Before writing or editing a chapter, read `rules/README.md` and every rule file relevant to the task. Treat them as mandatory.
- Before drafting, list the sources of truth you will use for the section and, if you want to use anything else, propose it to the user and wait for approval (`rules/00-sources-of-truth.md`).
- When sources disagree, present the competing statements side by side with their locations and ask the user which to follow. Do not pick one yourself.
- Always write the Vietnamese and English versions **together**, in the same change: every paragraph, caption, table and appendix you write in one version gets its equivalent in the other before you report the work as done.
- When drafting analysis or design sections, check whether the material would overload the main body. If it would, propose the split (what stays in the body, which dedicated appendix gets the rest) and apply it per `rules/01-structure.md`.
- After editing: run `latexmk` and `python tools/check_sync.py`, check `build/*.log` for errors, and go through `rules/08-review-checklist.md` before reporting the work as done.
- After changing visible layout (cover, tables, figures), render the affected PDF pages to images and check them before reporting.
- Never commit, push or open a pull request unless the user asks. When asked, follow `rules/07-git-workflow.md`.
