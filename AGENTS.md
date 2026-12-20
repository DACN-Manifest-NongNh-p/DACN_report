# AGENTS.md

Instructions for every AI agent (Claude Code, Codex, Cursor, Copilot, ...) working in this repository. This is the **primary** instruction file; `CLAUDE.md` imports it and adds a few Claude Code specifics.

**The rules in [`rules/`](rules/README.md) are mandatory.** Read `rules/README.md` and the rule files relevant to your task before writing or editing any report content. When a rule conflicts with your default behavior, the rule wins.

## What this repository is

The LaTeX source of the **Specialized Project (CO4029)** report at HCMUT. Project: *Building a real-time data-driven agricultural supply and demand matching and coordination platform* (Farmora). The report has **two versions** built from one shared frame: Vietnamese (`main_vi.tex`, the master version) and English (`main_en.tex`).

This is the **report** repository, not the system's code. Report content must come from the sources of truth below.

## Sources of truth

The workspace must contain these repositories side by side (see [`rules/00-sources-of-truth.md`](rules/00-sources-of-truth.md)):

```
<workspace>/
├── DACN_report/                   # this repository (the report)
├── agri-supply-demand-platform/   # system source code
└── farmora_docs/                  # business analysis, data specification, UML, AI architecture
```

| Source | Location | Used for |
|---|---|---|
| System code | `../agri-supply-demand-platform/` ([GitHub](https://github.com/DACN-Manifest-NongNh-p/agri-supply-demand-platform)) | Implementation, technology stack, architecture, tests |
| Project docs | `../farmora_docs/` ([GitHub](https://github.com/DACN-Manifest-NongNh-p/farmora_docs)) | Business context, processes `B0 → B8`, requirements, ERD, data specification, activity diagrams |
| Research document | [Google Doc](https://docs.google.com/document/d/1cqscavjEHf4sTCS6Om_HgrL2F548GB-kmVLLMVWF78I/edit?tab=t.kb95pbvbeu2m#heading=h.cdolmc5jivfs) | Research notes, related works, background |
| Reference library | [Google Drive folder](https://drive.google.com/drive/folders/1FFIy2hyDpSlq3HDeQWXDid6IjQIDMRih) | Papers and materials the team has collected |

If a sibling repository is missing, or you cannot read a Google document, **stop and ask the user**. Never fill the gap from memory or guesswork.

## Non-negotiable rules for agents

1. **No inference, no invention.** Every statement, number, test result and design detail must be traceable to a source of truth or to the writer. If information is missing, leave `% TODO: <what is missing>` and report it.
2. **No outside material without approval.** Do not bring any external source (paper, website, dataset, figure) into the report unless you have first **proposed it to the writer and they approved it**.
3. **Consistency before writing.** When several sources cover the same point, identify the arguments they agree on and write from those. If sources **disagree**, or a source disagrees with the existing report, present the conflict to the writer and **wait for their decision** before writing.
4. **Write Vietnamese and English together.** Whenever you write or edit content in one version, write or edit the matching content in the other version in the same change, so both say exactly the same thing (`rules/04-bilingual.md`). Run `python tools/check_sync.py`.
5. **Keep the main body readable.** When a section (especially analysis and design) carries too much description, design detail or too many diagrams, keep the essentials in the body and move the detail to a dedicated appendix, with an explicit reference to it (`rules/01-structure.md`, "Main body vs. appendices").
6. **Numbered citations.** Cite every source inline with `\cite{key}` where it is used, so it prints as `[1]`, `[2]`...; never type numbers by hand, never use `(Author, Year)` or `\nocite`. Several sources print as `[2, 3, 4]`; sources by the same author and year get a, b, c in the reference list; in comparison tables the citation goes in the cell it supports, not in the caption. The reference list is numbered in order of first citation (IEEE style).
7. **Keep the department template structure.** Do not add, remove or reorder chapters and sections unless the user asks. Adding a topic appendix under rule 5 is allowed.
8. **Git workflow.** Work on a branch, never on `main`; changes reach `main` only through a reviewed pull request. Do not commit or push unless the user asks.

## Commands

```powershell
latexmk                      # build both versions -> build/main_vi.pdf, build/main_en.pdf
latexmk main_vi.tex          # Vietnamese only
latexmk main_en.tex          # English only
latexmk -C                   # remove all build files (fixes builds stuck on stale .aux files)
python tools/check_sync.py   # check that content/vi and content/en have the same structure
```

After a build, check `build/main_vi.log` and `build/main_en.log` for errors (lines like `file.tex:<line>:`) and for `Overfull \hbox` warnings.

## Architecture

```
main_vi.tex / main_en.tex  → define \ContentDir, then load:
  common/preamble.tex      → packages
  lang/<vi|en>.tex         → babel, report title, and ALL fixed strings (cover labels, CHƯƠNG/CHAPTER, Hình/Figure, ...)
  common/metadata.tex      → language-independent data (course code, committee, member names and IDs)
  common/layout.tex        → numbered (IEEE) bibliography, chapter format, numbering, captions, header/footer
  common/body.tex          → order of all parts; \include{\ContentDir/<chapter>}
content/<vi|en>/           → content; same tree, same file names, same \labels in both versions
image/, references.bib     → shared by both versions
```

## Technical notes

- Each `\section` is a **chapter**, rendered as *CHƯƠNG n.* / *CHAPTER n.*, starting on a new page. Use `\subsection` and `\subsubsection` inside chapters.
- Content paths always use `\ContentDir`, e.g. `\input{\ContentDir/1_Introduction/1_1_Motivation}`.
- Every new file in `content/` starts with `% !TEX root = <relative path to main_vi.tex or main_en.tex>`.
- Language-dependent text in the frame goes into `lang/vi.tex` **and** `lang/en.tex` as `\Lbl...` macros, never hard-coded in `common/`.
- Unnumbered front parts (declaration, ...) use `\clearpage` → `\phantomsection` → `\section*{...}` → `\addcontentsline{toc}{section}{...}`.
- Appendices start with `\AppendixSection{<title>}` + `\label{app:...}`; they are numbered automatically in the order of the `\input` lines in `common/body.tex`, and their equations are numbered `PL<n>.<k>` / `A<n>.<k>`.
- Figures and tables are numbered 1, 2, 3, ... in one sequence across the whole report, appendices included. Equation numbers are `chapter.section.number`, reset at every `\subsection`.
- Code listings use `minted` (`-shell-escape` is set in `.latexmkrc`). Font encoding is `T5` in both versions.
- Only `build/main_vi.pdf` and `build/main_en.pdf` are tracked in git.
