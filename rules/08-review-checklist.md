# 08. Review checklist

The PR author goes through this list before opening a PR; the reviewer goes through it again before approving. Copy it into the PR description and tick each item.

## Sources and content

- [ ] Every statement is supported by the sources of truth (S1–S4); nothing is inferred or invented (`00`).
- [ ] No external source was used without the writer's approval; new sources are recorded in the PR (`00`).
- [ ] Conflicting sources were raised with the writer and the decision is recorded in the PR (`00`).
- [ ] Designed features are not presented as implemented (`00`).
- [ ] The section presents what its template row requires (`01`).
- [ ] The text describes the process and the results with evidence; ideas connect from paragraph to paragraph and chapter to chapter (`01`).
- [ ] Each file has its ownership header (type and owner), and the member task list is up to date (`01`).
- [ ] Sections with too much description, design detail or too many diagrams have the detail moved to a dedicated appendix, with a summary and an explicit reference left in the body (`01`, `03`).

## Style

- [ ] Clear, formal, concise; no filler, no long asides, no exaggeration (`02`).
- [ ] Vietnamese version: no mixing of English and Vietnamese within sentences; English terms only where allowed (`02`).
- [ ] Terms follow `06-terminology.md`; abbreviations are spelled out at first use and listed (`02`, `06`).
- [ ] Spelling and punctuation checked in both versions.

## Formatting

- [ ] Every figure and table has a caption and label and is referred to before it appears (`03`).
- [ ] Table captions are above the tables (`03`).
- [ ] Every part taken from a source carries a numbered `\cite{key}`; no `\nocite`, no hand-typed `[n]`; every key exists in `references.bib` (`05`).
- [ ] `latexmk` builds both versions with no errors and no `Overfull \hbox` warnings.
- [ ] No `??` in the PDF (broken references) and no leftover template comments in finished sections.

## Both versions

- [ ] Vietnamese and English versions written together, with the same content: same paragraphs, figures, tables and appendices in the same order (`04`).
- [ ] `python tools/check_sync.py` passes.

## Length (before merging a full chapter)

- [ ] Each version is still within 50–150 pages (`pdfinfo build/main_vi.pdf`, `pdfinfo build/main_en.pdf`) (`01`).
