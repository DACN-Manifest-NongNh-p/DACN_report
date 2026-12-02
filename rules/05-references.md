# 05. References

## No inline citations

- The text MUST NOT contain citation markers: no `[1]`, `[2]`, no `(Author, Year)`, no `\cite{...}`.
- **All sources are listed in the References section** at the end of the report.
- To keep track of where each source is used, register it with `\nocite{key}` in the content file where it is used (on its own line, at the end of the paragraph that relies on it). This adds the source to the References list without printing a marker.

```latex
... đoạn văn sử dụng nội dung từ nguồn ...
\nocite{fielding2000architectural}
```

- Only sources registered this way appear in the References list. A source in `references.bib` that is not registered anywhere is not printed.

## What must be referenced

As required by the template, from Chapter 1 to the end of the report:

- **Every part taken or adapted from another source**: papers, books, technical documentation, websites, standards, datasets, figures and diagrams.
- **Every part produced with AI assistance.**

Figures or tables reproduced or adapted from a source MUST have that source registered with `\nocite`. The caption SHOULD say *"Adapted from <Author> (<Year>)"* (VI: *"Điều chỉnh từ <Tác giả> (<Năm>)"*), so the reader knows the figure is not the team's own.

> TODO: how AI assistance is disclosed (e.g. one APA entry per AI tool with the version and the scope of use, plus a short statement in the Declaration).

## Approval

- A source MUST be approved by the section writer before it is used (`00-sources-of-truth.md`). Approved sources are kept in the shared reference library (S4).
- Only **real, verifiable** sources are allowed: each entry MUST be traceable through a DOI, ISBN or an official URL. Never add a source that cannot be found again.
- Prefer primary and authoritative sources: peer-reviewed papers, books, official documentation of a technology. Avoid personal blogs and sources without an identifiable author.

## Format: APA 7

- The References list is printed in **APA 7th edition** style (`biblatex` with `style=apa`, configured in `common/layout.tex`), ordered alphabetically by author.
- `references.bib` is shared by both versions.
- Entry keys: `<first author surname><year><first title word>`, lowercase, e.g. `fielding2000architectural`.
- Enter titles in **sentence case** (APA): `Architectural styles and the design of network-based software architectures`. Protect proper names with braces: `{React}`, `{PostgreSQL}`.
- Required fields by type:

| Type | Fields |
|---|---|
| `@article` | `author`, `title`, `journaltitle`, `year`, `volume`, `number`, `pages`, `doi` |
| `@inproceedings` | `author`, `title`, `booktitle`, `year`, `pages`, `publisher`, `doi` |
| `@book` | `author`, `title`, `year`, `publisher`, `edition` (if not the first) |
| `@thesis` / `@phdthesis` | `author`, `title`, `institution`/`school`, `year` |
| `@online` | `author` (or organization), `title`, `year`, `url`, `urldate` |
| `@software` | `author`, `title`, `version`, `year`, `url` |
