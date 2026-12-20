# 05. References

## Numbered citations

- Every part taken or adapted from a source MUST carry a numbered citation in the text: `[1]`, `[2]`, `[1, 3]`. Several sources in one citation print as one bracket with commas, `[2, 3, 4]` (never `[2], [3], [4]`); `citestyle=numeric` does this.
- Write it with `\cite{key}` (several sources: `\cite{key1,key2}`). Never type the number by hand, never use `(Author, Year)`, never use `\nocite`.
- Place the citation right after the claim it supports, before the final punctuation of the sentence or paragraph:

```latex
... đoạn văn sử dụng nội dung từ nguồn \cite{fielding2000architectural}.
```

- Numbers are assigned in order of first citation in the report and the References list follows the same order. Only cited sources are printed.
- In a comparison table, put each citation **in the cell whose statement it supports** (at the end of the cell text), not in the caption. A caption collects sources only for a figure or table reproduced or adapted from one source.
- Sources by the same author and year are told apart in the reference list by a letter after the author, `Vue.js (2026a)`, `Vue.js (2026b)`; it is added automatically (`common/layout.tex`), never type it. In the text the citation stays numeric.
- A figure or table taken from a source cites it in its caption. Give a short caption without the citation, so the List of Figures/Tables does not take the first numbers:

```latex
\caption[Tỷ lệ hộ nông nghiệp theo quy mô]{Tỷ lệ hộ nông nghiệp theo quy mô. Điều chỉnh từ \cite{worldbank2016vietnam}}
```

## What must be referenced

As required by the template, from Chapter 1 to the end of the report:

- **Every part taken or adapted from another source**: papers, books, technical documentation, websites, standards, datasets, figures and diagrams.
- **Every part produced with AI assistance.**

Figures or tables reproduced or adapted from a source (not comparison tables, see above) MUST cite it in the caption: *"Adapted from [n]"* (VI: *"Điều chỉnh từ [n]"*), so the reader knows the figure is not the team's own.

> TODO: how AI assistance is disclosed (e.g. one reference entry per AI tool with the version and the scope of use, plus a short statement in the Declaration).

## Approval

- A source MUST be approved by the section writer before it is used (`00-sources-of-truth.md`). Approved sources are kept in the shared reference library (S4).
- Only **real, verifiable** sources are allowed: each entry MUST be traceable through a DOI, ISBN or an official URL. Never add a source that cannot be found again.
- Prefer primary and authoritative sources: peer-reviewed papers, books, official documentation of a technology. Avoid personal blogs and sources without an identifiable author.

## Format: IEEE (numbered)

- The References list is printed in **IEEE** style (`biblatex` with `style=ieee`, configured in `common/layout.tex`), numbered in order of first citation.
- `references.bib` is shared by both versions.
- Entry keys: `<first author surname><year><first title word>`, lowercase, e.g. `fielding2000architectural`.
- Enter titles in **sentence case**: `Architectural styles and the design of network-based software architectures`. Protect proper names with braces: `{React}`, `{PostgreSQL}`.
- Required fields by type:

| Type | Fields |
|---|---|
| `@article` | `author`, `title`, `journaltitle`, `year`, `volume`, `number`, `pages`, `doi` |
| `@inproceedings` | `author`, `title`, `booktitle`, `year`, `pages`, `publisher`, `doi` |
| `@book` | `author`, `title`, `year`, `publisher`, `edition` (if not the first) |
| `@thesis` / `@phdthesis` | `author`, `title`, `institution`/`school`, `year` |
| `@online` | `author` (or organization), `title`, `year`, `url`, `urldate` |
| `@software` | `author`, `title`, `version`, `year`, `url` |
