# 01. Structure, length and content

## Department template

The report MUST follow the department template below. Chapters and sections MUST NOT be added, removed or reordered without team agreement (and the supervisor's, where needed); any agreed change is first recorded here.

Paths are relative to `content/<vi|en>/`. Both versions use the same file names.

### Front matter

| Part | VI version | EN version | File |
|---|---|---|---|
| Declaration (*Lời cam đoan*) | ✔ | ✔ | `0_Front_Matter/Declaration.tex` |
| Acknowledgements (*Lời cảm ơn*) | ✔ | ✔ | `0_Front_Matter/Acknowledgement.tex` |
| Summary (*Tóm tắt báo cáo*) | ✔ | ✘ | `0_Front_Matter/Summary.tex` |
| Abstract | ✘ | ✔ | `0_Front_Matter/Abstract.tex` |
| Contents, list of figures, list of tables | generated | generated | `common/body.tex` |
| List of abbreviations | ✔ | ✔ | `0_Front_Matter/Abbreviations.tex` |

### Chapters

| Chapter | Section | Must present | Folder |
|---|---|---|---|
| **1. Introduction** | 1.1 Motivation | *Why*: context and the real problems behind the project | `1_Introduction/` |
| | 1.2 Objectives | *What*: what the project sets out to achieve | |
| | 1.3 Scope | | |
| | 1.4 Significance | Practical and scientific significance | |
| | 1.5 Report structure | | |
| **2. Background knowledge and technologies** | 2.1, 2.2 | The knowledge and technologies the project relies on | `2_Background/` |
| | 2.3 Summary | Confirms that the background covers everything the project needs | |
| **3. Related works** | 3.1 | Similar/related works from reviewed papers and articles | `3_Related_Works/` |
| | 3.2 | Similar/related works from software, tools and systems | |
| | 3.3 Summary | The gaps in related works and the position of this project | |
| **4. Proposed system** | 4.1 Business context | Domain, business processes and rules; organization and policies, including legal and ethical issues | `4_Proposed_System/` |
| | 4.2 System description | Overview (purpose, objectives, positioning and scope, function groups); system users and their roles; business flow (each step with the parties involved). Research problems and challenges are not written here (decided by the writer); place them in 1.2/Chapter 3 and 4.4/Chapter 7 | |
| | 4.3 Requirements | Functional, non-functional and data requirements, analyzed per user group | |
| | 4.4 Summary | | |
| **5. Analysis and design** | 5.1 Analysis | Business process models (activity diagrams); interaction models (use cases with tabular descriptions) | `5_Analysis_Design/` |
| | 5.2 Technology solution | Front-end, back-end, AI; each choice justified by criteria and compared with alternatives | |
| | 5.3 Design | 5.3.1 → 5.3.10, one file each in `5_3_Design/` | |
| | 5.4 Summary | | |
| **6. Implementation and testing** | 6.1 Source code organization | Components of the code base, how they fit together and how the system is started | `6_Implementation_Testing/` |
| | 6.2 Front-end implementation | Directory structure; configuration and setup | |
| | 6.3 Back-end implementation | Directory structure; configuration and setup | |
| | 6.4 Database implementation | Schema, migrations, seed data | |
| | 6.5 AI agent implementation | Directory structure; configuration and setup | |
| | 6.6 Testing | | |
| | 6.7 Summary | | |
| **7. System evaluation** | 7.1 → 7.3 | Front-end, back-end and AI evaluation | `7_Evaluation/` |
| | 7.4 Summary | | |
| **8. Conclusion** | 8.1 Achievements | What has been done and achieved | `8_Conclusion/` |
| | 8.2 Future work | Every limitation of the current work, each linked to future work and to the capstone plan | |

### End matter

| Part | File |
|---|---|
| Capstone project plan (15 weeks) | `9_Capstone_Plan.tex` |
| References (IEEE, numbered) | generated from `references.bib` |
| Appendices 1, 2, ...: one appendix per topic of detailed material moved out of the main body | `Appendix/Appendix_<n>.tex` |

## Main body vs. appendices

The main body MUST stay readable: it presents the essential content, the reasoning and the results. **Detailed material that makes a section too long MUST be moved to an appendix**, in a section dedicated to that topic. This applies above all to the analysis and design parts (4.3, 5.1, 5.3), and also to implementation and testing (6.x).

### What goes to an appendix

Move material when a section presents **too much description, design detail or too many diagrams** for the reader to follow the main argument, typically:

| Material | Keep in the main body | Move to the appendix |
|---|---|---|
| Use cases (5.1.2) | The use case diagram(s) and the specifications of the key use cases | Specifications of all remaining use cases |
| Activity diagrams (5.1.1) | The diagrams of the main processes | Diagrams of all other processes and sub-processes |
| Sequence diagrams (5.3.3) | The diagrams of the most important flows | Diagrams of every other flow |
| Class diagrams (5.3.4) | The overview diagram | Detailed per-module diagrams |
| Database (5.3.5) | The ERD / overview schema and the main design decisions | Full data dictionary, every table and column |
| API (5.3.7) | API design principles and a representative example | Full endpoint list and request/response specifications |
| UI/UX (5.3.8) | Design principles and the key screens | All remaining screens |
| Directory trees, configuration files (6.2–6.5) | The top-level structure and the settings that matter for understanding the system | Full directory trees, complete configuration listings, environment variable tables |
| Test cases (5.3.9, 6.6) | Test strategy and a summary of results | Full test case tables |
| Requirements (4.3) | Requirements grouped and summarized per user group | Long detailed requirement tables |

Guidelines (SHOULD):

- More than **three** diagrams of the same kind in one section → keep the most important ones and move the rest.
- A table or a single specification longer than **about one page** → summarize it in the body and move the full version.
- Material the reader only needs for reference, not to understand the argument → appendix.

### How to move material

1. Each appendix covers **one topic**, e.g. "Use case specifications", "Sequence diagrams", "API specification", "Data dictionary", "User interface", "Test cases". Do not mix topics in one appendix.
2. The body keeps a short summary of what was moved and **refers to the appendix** explicitly, e.g. *"Đặc tả chi tiết các use case còn lại được trình bày tại Phụ lục~\ref{app:use-case-specifications}."* (EN: *"... are given in Appendix~\ref{app:use-case-specifications}."*).
3. Appendices are numbered in the order they are first referred to in the body.
4. Moved material keeps its quality requirements: captions, labels and both language versions. How to create an appendix: `03-latex-conventions.md`.
5. Appendix pages count toward the 50–150 page limit.

## Length

- Each version of the report MUST be **between 50 and 150 A4 pages**, counted on the final PDF from the cover to the last appendix page.
- Check the page count before every pull request: `pdfinfo build/main_vi.pdf` (line `Pages`).
- Length comes from substance, not padding: no repeated content, no oversized figures, no filler text.

Indicative page budget (SHOULD; adjust as the content requires, staying within 50–150 in total):

| Part | Pages |
|---|---|
| Front matter and lists | 8–12 |
| Ch. 1 Introduction | 4–8 |
| Ch. 2 Background | 8–20 |
| Ch. 3 Related works | 5–12 |
| Ch. 4 Proposed system | 8–20 |
| Ch. 5 Analysis and design | 15–40 |
| Ch. 6 Implementation and testing | 8–20 |
| Ch. 7 System evaluation | 4–12 |
| Ch. 8 Conclusion + capstone plan | 3–6 |

## Group content and individual content

The report MUST show clearly which content is the **group's shared work** and which is **each student's own work**.

- Every content file MUST start (after the `% !TEX root` line) with an ownership header:

  ```latex
  % Type: group | individual
  % Owner: <full name> (<student ID>)        % for group content: the coordinating member
  ```

- The **Member list** table (`0_Front_Matter/Member_Tasks.tex`) MUST list, for each student, the section numbers they wrote individually and the group sections they contributed to.
- Individual content SHOULD be organized as whole sections or subsections owned by one student, so that ownership maps cleanly to section numbers.

> TODO: the team's split of group vs. individual sections, by section number.

## Content quality

- The report MUST describe the **process** of carrying out the project (how decisions were made, what was tried, what changed) and the **results** achieved, in detail and with evidence.
- Ideas MUST connect: each chapter opens with a short paragraph on what it covers and how it follows from the previous chapter; each *Summary* section closes the chapter and leads into the next.
- Every design or technology choice MUST state the reason for it.
- Every claimed result MUST be backed by evidence from the sources of truth (code, tests, measurements, documents).
- The report MUST have no (or very few) presentation errors: spelling, numbering, references, formatting. See `08-review-checklist.md`.
- The guidance comments (`% ...`) at the top of each file come from the template. Keep them until the section is written, then remove them.
