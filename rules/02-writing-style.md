# 02. Writing style

## General

- The style MUST be **clear, formal and academic**. Use the first person plural: "nhóm" / "chúng tôi" in Vietnamese, *we* in English. MUST NOT use "em", "mình", "tôi".
- Write **only statements that are convincing and show value**: each paragraph makes a point and supports it with evidence. Remove anything that does not serve the argument.
- Be **concise**. MUST NOT add long notes, asides or over-explanations. Explain a concept only as far as the reader needs it to follow the report.
- One main idea per paragraph. Paragraphs SHOULD follow on from each other; use transitions so the reasoning reads as one line.
- MUST NOT exaggerate ("vượt trội", "hoàn hảo", "đột phá", *revolutionary*, *seamless*) unless measured results support the claim.
- Prefer continuous prose. Use bullet lists only for short, parallel items (e.g. a list of requirements).
- MUST NOT state anything the sources of truth do not support (`00-sources-of-truth.md`).

## Vietnamese version

- Write in **standard Vietnamese**. MUST NOT mix Vietnamese and English within sentences ("hệ thống sẽ handle request rồi trả về response").
- MUST NOT overuse English technical terms. Use the established Vietnamese term whenever one exists. Keep an English term only when:
  - it is a proper name (Spring Boot, React, Keycloak, PostgreSQL), or
  - no clear Vietnamese equivalent exists, or it is the standard name of a business object in the project (e.g. *Supply Lot*, *Term Sheet*).
- When a Vietnamese term is introduced, give the English term in parentheses **at its first occurrence only**, e.g. *lô hàng cung ứng (Supply Lot)*. Afterwards use one form consistently. See `06-terminology.md`.
- Spelling, punctuation and tone marks MUST be correct and consistent throughout.

## English version

- Use **American English** consistently.
- Section titles use *sentence case*, matching the existing titles.
- Vietnamese proper names keep their diacritics (Võ Thị Ngọc Châu).

## Abbreviations

- Spell out an abbreviation at its first occurrence, followed by the abbreviation in parentheses; afterwards use only the abbreviation.
- Every abbreviation used MUST appear in the *List of abbreviations* of both versions.

## Citations in the text

- MUST mark every part taken from a source with a numbered citation `\cite{key}` (printed `[1]`, `[2]`...), placed before the final punctuation of the sentence or paragraph that uses it. No `(Author, Year)` markers (`05-references.md`).
