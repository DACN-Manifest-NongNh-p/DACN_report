# 04. Keeping the two versions in sync

## Principles

- **Both versions are written together.** Every piece of content is written in Vietnamese **and** English in the same pass, so that the two versions say exactly the same thing. A section is not "done" in one language while the other is still pending.
- **AI agents MUST write both versions at the same time**: whenever an agent writes or edits a paragraph, figure caption, table or section in one version, it writes or edits the corresponding part of the other version in the same change, before reporting the work as done.
- The Vietnamese version is the **reference** when the two versions disagree: fix the English version to match it, unless the disagreement reveals an error in the Vietnamese text.
- Both versions MUST carry **the same content**: the same points, in the same order, with the same figures, tables, numbers and references. The English version is a full equivalent, not a summary or an extension.
- Write each version naturally in its own language (academic Vietnamese, academic American English) rather than translating word by word. Terms follow `06-terminology.md`.
- A pull request that changes only one version is not merged, unless the change is language-specific (e.g. a typo) and the description says so.

## Must be identical

- The list of files in `content/vi/` and `content/en/` (except `Summary.tex`, VI only, and `Abstract.tex`, EN only).
- The number and order of `\section`, `\subsection` and `\subsubsection` in each file.
- The number and order of paragraphs, figures, tables, lists and code listings in each section.
- All `\label`s, `\ref`s and `\nocite`s.
- Image paths (both versions share `image/`).
- The appendices: same files, same order, same `\AppendixSection` topics.
- The ownership header of each file.

## May differ

- Front matter: *Tóm tắt báo cáo* in VI, *Abstract* in EN.
- Captions and text inside tables (each in its own language).
- The *List of abbreviations* (the VI version has an extra Vietnamese-meaning column).

## Check

```powershell
python tools/check_sync.py
```

The script reports files present in only one version and files whose headings or labels differ. It cannot check that the content is equivalent, so the author and the reviewer MUST read both versions side by side.

> TODO: who reviews the English wording of each chapter.
