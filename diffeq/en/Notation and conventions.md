---
type: notation
tags: [diffeq, navigation]
---
# Notation and conventions

## Two views

| | Obsidian (`diffeq/`) | GitHub (`diffeq-github/`) |
|---|---|---|
| How to open | Obsidian → **Open folder as vault** → `diffeq` | browse the repository on GitHub |
| Links | `[[wikilinks]]` to notes, headings and `^id` blocks; embeds `![[…]]` | relative links and anchors; embedded blocks are expanded in place |
| Formulas | `$…$` and `$$…$$` | `` $`…`$ `` and ```` ```math ```` blocks |
| Definitions and theorems | `[!definition]`, `[!theorem]`, … callouts | blockquotes with a bold label |
| Proofs and solutions | folded `[!proof]-`, `[!tip]-` callouts | `<details>` blocks |
| PDF pages | `![[Lec01.pdf#page=N]]` (local PDFs needed) | a link to the transcription section `#sN` |

The source is `diffeq/`; `python3 scripts/build_views.py` rebuilds the GitHub view. Edit the source.

## Slide references

- `[[Lec05.pdf#page=8|L5, sl. 8]]` is page 8 of `Lec05.pdf`. The slide number is the number of the **physical PDF page**, not the counter in the footer.
- `[[Lec05-en#^s8]]` is the same slide in the transcription `Sources/Text/Lec05-en.md` (Russian `Lec05`, Spanish `Lec05-es`).
- Lecture 11 was published as two files: `Lec11a` (part 1) and `Lec11b` (part 2).

## Issue markers `⟦ID⟧`

A marker holds the type, the lecture and the PDF page: for example, `⟦T-L05P17⟧` is type `T`, lecture 5, page 17 (page `00` means the whole file). Every marker is described in the [[Issues register]]; the Russian and Spanish editions have their own registers with the same markers.

| Type | Meaning |
|---|---|
| `A` | ambiguity of a handwritten word or symbol |
| `F` | a formula garbled by the text layer and restored from the image |
| `U` | the page is upside down or mirrored in the PDF |
| `S` | a discrepancy in notation or numbering, or a misprint in the source |
| `G` | the page has no text |
| `T` | a probable misprint (an index, a limit, a sign) |
| `M` | a mathematical inconsistency or a missing step |

An adopted fix is shown in the note next to the marker, and the slide's version is quoted in a `[!warning]` callout. The transcriptions stay as on the slides.

## Callouts and statuses

| Callout | Meaning |
|---|---|
| `[!definition]`, `[!theorem]`, `[!lemma]` | statements from the slides |
| `[!proof]-` | a proof from the boards (folded) |
| `[!gap]` | what the slides do not contain |
| `[!external]` | an addition beyond the lecture material (`needs-check`) |
| `[!warning]` | a misprint on the slide and the adopted fix |

The `status` property: `verified` means checked against the page images; `needs-check` means the note has open markers.

## Translation

This edition is a translation of the Russian vault. Formulas, block ids and slide references are unchanged, so every note points to the same PDF pages. Each exam answer keeps the Russian wording of the question as the `original` property; the exam itself is in Russian. The Russian abbreviations are translated as follows: ОДУ → ODE, ЛДУ-n → LDE-n, ОЛДУ-n (also ОДЛУ-n, ЛОДУ-n on the slides) → HLDE-n, ЛНДУ-n → ILDE-n, ФСР → FSS, (Н)/(Д) → (N)/(S). All terms are in the [[Glossary]].

## Additions by Claude

Notes tagged `#added-by-claude` with the property `added_by: claude` are not from the lectures: the [[Practice — contents|practice problems]] (114 problems with sympy-checked answers). The English and Spanish editions are translations of the Russian vault.

## Languages

| Русский | English | Español |
|---|---|---|
| [[00 Старт]] | [[00 Start]] | [[00 Inicio]] |
| [[Глоссарий]] | [[Glossary]] | [[Glosario]] |
| [[Практикум — оглавление]] | [[Practice — contents]] | [[Práctica — índice]] |
