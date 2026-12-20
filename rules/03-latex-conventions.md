# 03. LaTeX conventions

## Files

- Each chapter has a main file `content/<lang>/<N>_<Name>.tex` holding `\section{...}` and `\label{sec:...}`; it only `\input`s its section files.
- Each section n.m is its own file in the chapter's folder and starts with `\subsection{...}`.
- Paths MUST use `\ContentDir`:

  ```latex
  \input{\ContentDir/4_Proposed_System/4_1_Business_Context}
  ```

- Every new file in `content/` MUST start with `% !TEX root = ...` (relative path to `main_vi.tex` or `main_en.tex`), followed by the ownership header (`01-structure.md`).
- Starred headings (`\section*`, `\subsection*`) MUST NOT be used inside chapters, so the contents and numbering stay correct. (Appendices are the exception; see below.)
- Heading levels inside a chapter: `\subsection` (n.m), `\subsubsection` (n.m.k), `\subsubsubsection` (n.m.k.l, defined in `common/layout.tex`). `\paragraph` is an unnumbered run-in heading inside a section.
- Fixed strings of the frame (labels, part titles) belong in `lang/vi.tex` and `lang/en.tex`, never hard-coded in `common/`.

## Labels and cross-references

Labels are lowercase, hyphen-separated, with a type prefix. Both versions MUST use **the same label**.

| Type | Prefix | Example |
|---|---|---|
| Chapter, section | `sec:` | `sec:business-context` |
| Figure | `fig:` | `fig:system-architecture` |
| Table | `tab:` | `tab:functional-requirements` |
| Equation | `eq:` | `eq:matching-score` |
| Code listing | `lst:` | `lst:matching-service` |
| Appendix | `app:` | `app:use-case-specifications` |

Reference with the type word and a non-breaking space: `Hình~\ref{fig:erd}`, `Bảng~\ref{tab:...}`, `Chương~\ref{sec:...}` (EN: `Figure~\ref{...}`, `Table~\ref{...}`, `Chapter~\ref{...}`).

## Figures

- Images live in `image/chapterN/`; file names are lowercase and hyphenated (`system-architecture.png`). Prefer `.pdf` (vector) or high-resolution `.png` for diagrams.
- Every figure MUST have a `\caption` (below the figure) and a `\label`, and MUST be referred to in the text **before** it appears.
- Figures MUST float (`[!htbp]`), never `[H]`, and `\Needspace` MUST NOT be used to force a break: text must fill every page, so no page may end with a large blank gap before a figure or heading (blank space is acceptable only before a new chapter or appendix, or where a single table row cannot be split). After a build, check the page images for gaps.
- In an appendix where a diagram introduces the tables after it (use case specifications, database tables), put `\FloatBarrier` right after the figure, so the diagram is never pushed past its own tables.
- A list placed directly under a `\paragraph{...}` heading MUST start with `\begin{itemize}[beginpenalty=10000]` (or `enumerate`), so the run-in heading is never left alone at the bottom of a page.
- Text inside figures MUST be legible at print size.

```latex
\begin{figure}[!htbp]
    \centering
    \includegraphics[width=0.9\textwidth]{image/chapter5/system-architecture.png}
    \caption{Kiến trúc tổng quan của hệ thống Farmora}
    \label{fig:system-architecture}
\end{figure}
```

## Tables

- The caption MUST be placed **above the table**: write `\caption` and `\label` **before** the table rows.
- Every table MUST have a `\label` and be referred to in the text before it appears.
- Tables longer than one page use `longtable`. The caption is the first row, `\caption{...} \label{...} \\`, inside the `\endfirsthead` block; the `\endhead` block repeats only the column headings on later pages (no caption, no "continued" note).

```latex
\begin{longtable}{|l|l|}
    \caption{Các yêu cầu chức năng chính} \label{tab:functional-requirements} \\
    \hline
    \textbf{Mã} & \textbf{Yêu cầu} \\
    \hline
    \endfirsthead
    \hline
    \textbf{Mã} & \textbf{Yêu cầu} \\
    \hline
    \endhead
    FR-01 & ... \\
    \hline
\end{longtable}
```

> TODO: one table style for the whole report (full grid as above, or `booktabs`).

## Appendices

When to move material to an appendix: `01-structure.md`, "Main body vs. appendices".

- Each appendix is one file `content/<lang>/Appendix/Appendix_<n>.tex`, in **both** languages, starting with `\AppendixSection{<title>}` and a label with the `app:` prefix:

  ```latex
  \AppendixSection{Đặc tả use case}          % EN: \AppendixSection{Use case specifications}
  \label{app:use-case-specifications}
  ```

- `\AppendixSection` prints *Phụ lục n -- Title* / *Appendix n -- Title*, adds it to the contents and numbers it automatically. Never write the number by hand.
- Add the file to the appendix list in `common/body.tex` (`\input{\ContentDir/Appendix/Appendix_<n>}`). The order of these lines is the numbering order.
- Inside an appendix, use `\subsection*` / `\subsubsection*` for sub-headings. Figures and tables continue the report-wide sequence (1, 2, 3, ...); equations are numbered automatically as `PL<n>.<k>` (VI) / `A<n>.<k>` (EN).
- Refer to an appendix with `Phụ lục~\ref{app:...}` / `Appendix~\ref{app:...}`.

## Code

- Use `minted`, with short excerpts that illustrate a point. MUST NOT paste whole files.

```latex
\begin{minted}[fontsize=\small, breaklines]{java}
// ...
\end{minted}
```

## Typography

- A space between a number and its unit: `50~ms`, `2~GB`.
- Dashes: `--` for ranges (`2--5`), `---` for a dash within a sentence (EN).
- Cite sources with `\cite{key}` (several keys: `\cite{a,b}`); never `\nocite` or hand-typed `[1]`. In a comparison table, put each `\cite` in the cell of the statement it supports, not in the caption. A caption with a citation needs a short caption without it, `\caption[short]{long \cite{key}}`, so the lists of figures/tables do not change the numbering (`05-references.md`).
- After every build, there MUST be no LaTeX errors and no `Overfull \hbox` warnings in `build/*.log`.
