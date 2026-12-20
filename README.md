# Farmora — Specialized Project Report (CO4029)

**English** | [Tiếng Việt](README.vi.md)

LaTeX source of the Specialized Project (CO4029) report at Ho Chi Minh City University of Technology (HCMUT), Faculty of Computer Science and Engineering.

> **Project:** Building a real-time data-driven agricultural supply and demand matching and coordination platform (*Farmora*)
> **Supervisor:** Assoc. Prof. Dr. Võ Thị Ngọc Châu · **Committee:** 3L · **Major:** Computer Science

The report is written in **two languages** from a single shared frame:

| Version | Root file | Output |
|---|---|---|
| Vietnamese | [`main_vi.tex`](main_vi.tex) | [`build/main_vi.pdf`](build/main_vi.pdf) |
| English | [`main_en.tex`](main_en.tex) | [`build/main_en.pdf`](build/main_en.pdf) |

## Team

| Name | Student ID |
|---|---|
| Huỳnh Minh Tiến | 2313425 |
| Trần Nguyễn Phú Nghĩa | 2312284 |
| Nguyễn Ngọc Trúc Quỳnh | 2312912 |

## Contents

- [Workspace and sources](#workspace-and-sources)
- [Requirements](#requirements)
- [Building](#building)
- [Project structure](#project-structure)
- [Writing the report](#writing-the-report)
- [Workflow](#workflow)
- [Troubleshooting](#troubleshooting)

## Workspace and sources

The report is written from the team's own sources of truth. Clone the three repositories **side by side**, with their default folder names:

```powershell
git clone https://github.com/DACN-Manifest-NongNh-p/DACN_report.git
git clone https://github.com/DACN-Manifest-NongNh-p/agri-supply-demand-platform.git
git clone https://github.com/DACN-Manifest-NongNh-p/farmora_docs.git
```

| Source | Content |
|---|---|
| [`agri-supply-demand-platform`](https://github.com/DACN-Manifest-NongNh-p/agri-supply-demand-platform) | System source code |
| [`farmora_docs`](https://github.com/DACN-Manifest-NongNh-p/farmora_docs) | Business analysis, data specification, UML, AI architecture |
| [Research document](https://docs.google.com/document/d/1cqscavjEHf4sTCS6Om_HgrL2F548GB-kmVLLMVWF78I/edit?tab=t.kb95pbvbeu2m#heading=h.cdolmc5jivfs) | Research notes and related works |
| [Reference library](https://drive.google.com/drive/folders/1FFIy2hyDpSlq3HDeQWXDid6IjQIDMRih) | Collected papers and materials |

How these sources may be used is defined in [`rules/00-sources-of-truth.md`](rules/00-sources-of-truth.md).

## Requirements

| Tool | Purpose | Notes |
|---|---|---|
| [MiKTeX](https://miktex.org/download) or [TeX Live](https://tug.org/texlive/) | `pdflatex`, `biber`, `latexmk` | With MiKTeX, enable *Install missing packages on-the-fly* |
| [Strawberry Perl](https://strawberryperl.com/) | Runs `latexmk` | Required with MiKTeX on Windows; TeX Live on Linux/macOS ships Perl |
| [Python 3](https://www.python.org/downloads/) + [Pygments](https://pygments.org/) | Code highlighting (`minted`), `tools/check_sync.py` | `pip install Pygments` |
| [VS Code](https://code.visualstudio.com/) + [LaTeX Workshop](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop) | Editing and preview | Optional |

Check the installation (restart the terminal or VS Code after installing so the new `PATH` is picked up):

```powershell
pdflatex --version
biber --version
latexmk --version
pygmentize -V
```

## Building

```powershell
latexmk                 # both versions -> build/main_vi.pdf, build/main_en.pdf
latexmk main_vi.tex     # Vietnamese only
latexmk main_en.tex     # English only
latexmk -c              # remove intermediate files
```

All options (`-shell-escape` for `minted`, `biber`, output directory `build/`) are set in [`.latexmkrc`](.latexmkrc), so no extra flags are needed.

**In VS Code:** open the `DACN_report` folder as the workspace. Every file in `content/vi/` and `content/en/` starts with a `% !TEX root = …` line, so saving a file rebuilds the matching version. Files in `common/` and `lang/` are shared by both versions; after editing them, run `latexmk` in the terminal to rebuild both.

## Project structure

```
DACN_report/
├── main_vi.tex, main_en.tex   # Root files: select the language and the content folder
├── common/                    # Shared frame (no language-specific text)
│   ├── preamble.tex           #   packages
│   ├── metadata.tex           #   course code, committee, member names and IDs
│   ├── layout.tex             #   chapter format, numbering, header/footer, bibliography
│   ├── titlepage.tex          #   cover page
│   ├── members.tex            #   member list table
│   └── body.tex               #   order of all parts of the report
├── lang/
│   ├── vi.tex                 # Vietnamese strings: title, cover labels, captions, ...
│   └── en.tex                 # English strings
├── content/
│   ├── vi/                    # Vietnamese content
│   └── en/                    # English content (same files, same labels)
│       ├── 0_Front_Matter.tex, 0_Front_Matter/   # declaration, acknowledgements, abstract/summary, abbreviations
│       ├── 1_Introduction.tex, 1_Introduction/   # one file per chapter + one file per section
│       ├── ...                                   # chapters 2–8
│       ├── 9_Capstone_Plan.tex                   # 15-week capstone project plan
│       └── Appendix/
├── image/                     # Figures shared by both versions (image/chapterN/)
├── references.bib             # Bibliography shared by both versions
├── rules/                     # Mandatory writing rules (sources, structure, style, references, git workflow)
├── tools/check_sync.py        # Checks that content/vi and content/en match
├── AGENTS.md, CLAUDE.md       # Instructions for AI coding agents
└── build/                     # Build output (only the two PDFs are committed)
```

The report follows the department template:

| Part | Vietnamese | English |
|---|---|---|
| Front matter | Lời cam đoan, Lời cảm ơn, Tóm tắt báo cáo | Declaration, Acknowledgements, Abstract |
| Lists | Mục lục, Danh mục từ viết tắt, hình, bảng | Contents, abbreviations, figures, tables |
| Chapter 1 | Giới thiệu | Introduction |
| Chapter 2 | Kiến thức và công nghệ nền tảng | Background knowledge and technologies |
| Chapter 3 | Công trình liên quan | Related works |
| Chapter 4 | Hệ thống đề xuất | Proposed system |
| Chapter 5 | Phân tích và thiết kế | Analysis and design |
| Chapter 6 | Hiện thực và kiểm thử | Implementation and testing |
| Chapter 7 | Đánh giá hệ thống | System evaluation |
| Chapter 8 | Tổng kết | Conclusion |
| Plan | Kế hoạch thực hiện Đồ án tốt nghiệp | Capstone Project Plan |
| End matter | Tài liệu tham khảo (IEEE), Phụ lục | References (IEEE), Appendices |

## Writing the report

The writing rules in [`rules/`](rules/README.md) are **mandatory** for every member and every AI agent. The essentials:

- **Sources:** write only from the sources of truth, selectively and without inference. External material needs the section writer's approval; conflicting sources are confirmed with the writer before writing.
- **Length:** 50–150 A4 pages per version, with group content and each student's individual content clearly identified.
- **Style:** clear, formal and concise; no mixing of English and Vietnamese, no overuse of English terms.
- **References:** every source is cited inline with `\cite{key}`, printed as a numbered marker `[1]`, `[2]`...; the list is numbered in order of first citation (**IEEE** style).
- **Tables:** caption **above** the table.
- **Appendices:** sections overloaded with description, design detail or diagrams keep the essentials in the body; the detail moves to a dedicated appendix (`\AppendixSection{...}`).
- **Both versions:** every file in `content/vi/` has a counterpart in `content/en/` with the same headings and `\label`s; paths use `\ContentDir`.
- Unfinished places are marked `% TODO`.

## Workflow

Details: [`rules/07-git-workflow.md`](rules/07-git-workflow.md).

1. Create a branch from the latest `main`, one per chapter (or section): `chapter/4-proposed-system`.
2. Write the Vietnamese and English versions together, on that branch.
3. Run `latexmk` and `python tools/check_sync.py`, and go through [`rules/08-review-checklist.md`](rules/08-review-checklist.md).
4. Commit the sources together with the rebuilt `build/main_vi.pdf` and `build/main_en.pdf`.
5. Open a pull request; it is merged (squash) after at least one other member approves. Nobody commits to `main` directly.

## Troubleshooting

| Problem | Fix |
|---|---|
| `spawn pdflatex ENOENT` | VS Code cannot find MiKTeX in `PATH`: restart VS Code |
| `MiKTeX could not find the script engine 'perl'` | Install Strawberry Perl, then restart VS Code |
| `You must invoke LaTeX with the -shell-escape flag` | Build with `latexmk` (it reads `.latexmkrc`) |
| `You must have 'pygmentize' installed` | `pip install Pygments` |
| `minted v3 ... could not find output directory` | Build with `latexmk`, which sets `TEXMF_OUTPUT_DIRECTORY` |
| `I can't write on file 'content/....aux'` | Build with `latexmk`, which creates `build/content/<lang>/` |
| `Undefined control sequence \ContentDir` | A sub-file was compiled on its own: check its `% !TEX root` line |
| References section is missing or incomplete | Rebuild so `biber` runs; only sources cited with `\cite{key}` are listed |
| `??` in the table of contents or references | Build once more |
