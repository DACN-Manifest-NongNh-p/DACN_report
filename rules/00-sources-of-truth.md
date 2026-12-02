# 00. Sources of truth

The report describes **what the team actually did and found**. Its content MUST come from the sources below, used selectively and without speculation.

## Required workspace

Every writer MUST clone the three repositories **side by side**, using their default folder names:

```
<workspace>/
├── DACN_report/                   # this repository (the report)
├── agri-supply-demand-platform/   # system source code
└── farmora_docs/                  # project documentation
```

```powershell
git clone https://github.com/DACN-Manifest-NongNh-p/DACN_report.git
git clone https://github.com/DACN-Manifest-NongNh-p/agri-supply-demand-platform.git
git clone https://github.com/DACN-Manifest-NongNh-p/farmora_docs.git
```

Before writing, pull the latest `main` of the two source repositories, so the report describes their current state.

## Sources

| # | Source | What it is the source of truth for |
|---|---|---|
| S1 | [`farmora_docs`](https://github.com/DACN-Manifest-NongNh-p/farmora_docs) | Business context, actors, processes `B0 → B8`, business rules, requirements (`analysis/`), data model and ERD (`data-specification/`), activity diagrams (`uml/`), AI architecture (`AI Architecture/`) |
| S2 | [`agri-supply-demand-platform`](https://github.com/DACN-Manifest-NongNh-p/agri-supply-demand-platform) | What is implemented, technology stack and versions, architecture as built, APIs, database migrations, tests, and the status of each feature (real vs. prototype) |
| S3 | [Research document (Google Doc)](https://docs.google.com/document/d/1cqscavjEHf4sTCS6Om_HgrL2F548GB-kmVLLMVWF78I/edit?tab=t.kb95pbvbeu2m#heading=h.cdolmc5jivfs) | Research notes, background knowledge, related works and their analysis |
| S4 | [Reference library (Google Drive)](https://drive.google.com/drive/folders/1FFIy2hyDpSlq3HDeQWXDid6IjQIDMRih) | Papers and materials the team has already collected and accepted as references |

When the sources disagree about the **system**, S2 (the code) describes what exists and S1 describes what is designed. The report MUST say which one it describes, e.g. "designed" vs. "implemented", and MUST NOT present a designed feature as implemented.

AI agents usually cannot open S3 and S4. In that case the writer MUST provide the relevant excerpt (exported text or file). An agent MUST NOT write about S3/S4 content it has not been given.

## How to use the sources

1. **Selective.** Use only the parts of a source that support the section being written. Do not copy whole documents or summarize sources for their own sake.
2. **No inference.** Do not state anything the sources do not state: no guessed numbers, no assumed results, no invented features, users, metrics or test outcomes. If something is missing, leave `% TODO: <what is missing and where it should come from>` and raise it with the writer.
3. **No outside material without approval.** Any source outside S1–S4 (paper, book, website, standard, dataset, figure, AI-generated text) MUST be **proposed to the section writer first**, with what it would support and why. It is used only after the writer approves it, and is then added to S4 and to `references.bib`.
4. **Find agreement first.** When several sources cover the same point, identify the statements they agree on and build the argument from those, so the report presents one consistent position.
5. **Resolve conflicts before writing.** If sources contradict each other, or a source contradicts something already written in the report, the conflict MUST be shown to the writer (the competing statements, side by side, with their locations). Nothing is written on that point until the writer confirms which position to take. Record the decision in the pull request description.

## Rules specific to AI agents

- Before drafting a section, list the sources you will use (by S-number and file or heading).
- Never fill gaps from general knowledge without telling the writer it is not from S1–S4 and getting approval.
- Report every conflict and every missing piece of information instead of resolving it silently.
