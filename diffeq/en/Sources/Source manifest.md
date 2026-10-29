---
type: manifest
status: verified
part: [1, 2]
language: ru
---
# MANIFEST — sources of the course “Differential equations”

Compiled at stage 0 (part 1 of the archive). Language of the original notes: Russian; this page is the English translation.

## Where everything came from

- `difur.txt` in the repository root is a **Git LFS pointer** (134 bytes, object of 110 086 552 bytes). The object itself is not accessible from the sandbox; it was **not used**.
- On `main` the user added `difur_part_1.txt` (58 661 083 bytes) and `difur_part_2.txt` (51 425 491 bytes) — two **standalone AES-encrypted zip archives** with 9 files each. Downloaded via `codeload.github.com`.
- The password was passed via the environment variable `DIFFEQ_ZIP_PWD`, read from a file outside the repository (`/tmp/diffeq/.pwd`, permissions 600, deleted after unpacking). The password did not end up in the repository, logs, process names or notes.
- Unpacking: `pyzipper` (AES), `/tmp/diffeq/extract/part1/`, zip-slip check, skipping `__MACOSX` and `.DS_Store`. The original archives were not modified and are not committed.
- Branch: `arena/f06012ab-difur` (the session branch is fixed; the requested `import/diffeq-exam` is not available).

## Part 1 — processed (lectures 1–9)

Total size of the PDFs: 57.7 MiB (> 50 MB). By the user's decision **the PDFs are not committed to the repository**: the rule `diffeq/Источники/PDF/` was added to `.gitignore`. The local copies stay in place and are available to Obsidian; after cloning the vault, the PDFs must be put there by hand.

| Original name in the archive | Normalized name | Pages | Text layer | Size | Suspicions |
|---|---|---:|---|---:|---|
| `ode25_26_lecture_1_notes.pdf` | `Lec01.pdf` | 20 | partial | 5.7 MiB | boards without text: 5 pp. (4, 5, 6, 13, 16); garbled symbols in formulas; slides printed: 15 | 
| `ode25_26_lecture_2_note.pdf` | `Lec02.pdf` | 24 | partial | 8.6 MiB | boards without text: 8 pp. (7, 11, 13, 14, 17, 21, 22, 23); garbled symbols in formulas; slides printed: 16 | 
| `ode25_26_lecture_3_notes.pdf` | `Lec03.pdf` | 20 | partial | 8.5 MiB | boards without text: 9 pp. (6, 9, 11, 12, 13, 17, 18, 19, 20); garbled symbols in formulas; footer counter: 12 (discrepancy, see the issues register); typeset slides: 11 | 
| `ode25_26_lecture_4_notes.pdf` | `Lec04.pdf` | 11 | partial | 2.9 MiB | boards without text: 4 pp. (5, 6, 10, 11); garbled symbols in formulas; slides printed: 7 | 
| `ode25_26_lecture-5_notes.pdf` | `Lec05.pdf` | 18 | partial | 10.0 MiB | boards without text: 8 pp. (5, 6, 9, 10, 12, 16, 17, 18); garbled symbols in formulas; slides printed: 10 | 
| `ode25_26_lecture_6_notes.pdf` | `Lec06.pdf` | 16 | partial | 1.9 MiB | boards without text: 2 pp. (8, 11); garbled symbols in formulas; slides printed: 14 | 
| `ode25_26_lecture_7_notes.pdf` | `Lec07.pdf` | 15 | partial | 7.7 MiB | boards without text: 9 pp. (6, 8, 9, 10, 11, 12, 13, 14, 15); garbled symbols in formulas; slides printed: 6 | 
| `ode25_26_lecture_8_notes.pdf` | `Lec08.pdf` | 13 | partial | 5.7 MiB | boards without text: 6 pp. (6, 7, 9, 10, 12, 13); garbled symbols in formulas; slides printed: 7 | 
| `ode25_26_lecture_9_notes.pdf` | `Lec09.pdf` | 14 | partial | 6.8 MiB | boards without text: 6 pp. (6, 7, 9, 10, 13, 14); garbled symbols in formulas; slides printed: 8 | 

Dates on the title slides: L01 — September 4, 2025, L02 — September 11, 2025, L03 — September 18, 2025, L04 — September 25, 2025, L05 — October 2, 2025, L06 — October 2, 2025, L07 — October 16, 2025, L08 — October 23, 2025, L09 — October 30, 2025. Lectures 5 and 6 bear the same date — see `Issues register.md`.

**The normalized names are fixed** and never change again: they are the targets of the links `[[LecNN.pdf#page=N]]` and `[[LecNN#^sN]]`.

## Numbering of pages and slides

**The section number in a transcription = the page number of the PDF.** The page-by-page transcriptions of part 1 are in `Sources/Text/Lec01-en.md` … `Lec09-en.md` (151 sections for 151 pages); the extracted figures are in `Источники/Рисунки/`, the issues register is `Issues register.md`. The typeset slides themselves carry a printed counter of the form `k / M`, which does not match the page number: handwritten “board” pages without a footer are inserted between them (step-by-step reveals / handwritten insertions). Each section of `Text/LecNN-en.md` gives both the printed number and the page type. The links `^sN` and `#page=N` always refer to the PDF page. In lecture 3 the footer counter (12) is one more than the number of typeset slides (11 = 20 − 9 boards) — probably a misprint in the source, see `Issues register.md`.

## Part 2 — postponed (lectures 10–16 and the questions)

The second archive was unpacked only as far as its table of contents (names and sizes were taken from the zip central directory; the contents were not read). As instructed by the user, the exam questions and the second half of the lectures are processed **later**.

| File name in part 2 | Size | Planned use |
|---|---:|---|
| `ode25_26_lecture_10_notes.pdf` | 6.95 MiB | course lecture — stage 0/1 of the second batch (later) |
| `ode25_26_lecture_11_part1_notes.pdf` | 2.59 MiB | course lecture — stage 0/1 of the second batch (later) |
| `ode25_26_lecture_11_part2_notes.pdf` | 2.95 MiB | course lecture — stage 0/1 of the second batch (later) |
| `ode25_26_lecture_12_notes.pdf` | 6.29 MiB | course lecture — stage 0/1 of the second batch (later) |
| `ode25_26_lecture_13_notes.pdf` | 9.07 MiB | course lecture — stage 0/1 of the second batch (later) |
| `ode25_26_lecture_14_notes.pdf` | 3.10 MiB | course lecture — stage 0/1 of the second batch (later) |
| `ode25_26_lecture_15_notes.pdf` | 12.13 MiB | course lecture — stage 0/1 of the second batch (later) |
| `ode25_26_lecture_16_notes.pdf` | 7.61 MiB | course lecture — stage 0/1 of the second batch (later) |
| `Вопросы к экзамену.docx` | 0.02 MiB | list of exam questions — verbatim, with the original numbering (stage 3, later) |

## Non-PDF files

- `Вопросы к экзамену.docx` (“Exam questions”, part 2) is the only non-PDF file in the archives; it will be extracted at stage 3 and used as the verbatim list of questions. Not read yet.
- `.gitattributes` in the root tracks `difur.txt` as LFS; it has nothing to do with the new folders and was not changed.
- Inside the archives there are no `__MACOSX`, no `.DS_Store` and no nested folders.

## Known limitations of the source

1. The text layer of the typeset slides is garbled by the export (CM fonts without a correct ToUnicode map): `⇢` instead of `⊂`, `!` instead of `→`, `8` instead of `∀`, `9` instead of `∃`, `⌘` instead of `≡`, `↵` instead of `α`, `@` instead of `∂`. Restoration is done from the page image; doubtful places are marked `⟦ID⟧` and entered in `Issues register.md`.
2. The handwritten “boards” have no text layer (vector curves); they were read from the page rendering.
3. Some figures are raster insertions; they are extracted to `Источники/Рисунки/`.

---

## Part 2 — processed (lectures 10–16, exam questions)

The import was done in the branch `import/diffeq-exam-part2` (created from `main` with part 1). The archive `difur_part_2.txt` is an AES-encrypted zip (signature `PK\x03\x04`, version 5.1, method 99). The password was passed via an environment variable from a temporary file outside the repository (permissions 600, deleted right after unpacking); it did not end up in commands, logs, notes or commits. Unpacking: `pyzipper`, directory `/tmp/diffeq/extract/part2/`, zip-slip check, skipping `__MACOSX`/`.DS_Store` (there are none in the archive). The archive was not modified and is not committed.

Total size of the part 2 PDFs: **50.69 MiB (53.16 MB) > 50 MB** — the `.gitignore` rule from part 1 (`diffeq/Источники/PDF/`) remains in force, so the PDFs are not committed. Local copies `Lec10.pdf` … `Lec16.pdf` are in `Источники/PDF/`.

| Original name in the archive | Normalized name | Pages | Text layer | Size | Suspicions |
|---|---|---:|---|---:|---|
| `ode25_26_lecture_10_notes.pdf` | `Lec10.pdf` | 14 | partial | 6.95 MiB | boards without text: 7 pp. (5–7, 11–14); the footer says “lecture 9” ⟦T-L10P00⟧; slides printed: 7 |
| `ode25_26_lecture_11_part1_notes.pdf` | `Lec11a.pdf` | 7 | partial | 2.59 MiB | boards without text: 2 pp. (5, 6); handwritten notes on typeset slide 7; slides printed: 5 |
| `ode25_26_lecture_11_part2_notes.pdf` | `Lec11b.pdf` | 11 | partial | 2.95 MiB | boards without text: 4 pp. (6, 9–11); slides printed: 7 |
| `ode25_26_lecture_12_notes.pdf` | `Lec12.pdf` | 14 | partial | 6.29 MiB | boards without text: 6 pp. (6, 9–12, 14); the subsection header is unreadable ⟦S-L12P04⟧; slides printed: 8 |
| `ode25_26_lecture_13_notes.pdf` | `Lec13.pdf` | 17 | partial | 9.07 MiB | boards without text: 9 pp. (5–7, 9, 10, 13–15, 17); decorative raster pictures on p. 2; slides printed: 8 |
| `ode25_26_lecture_14_notes.pdf` | `Lec14.pdf` | 9 | partial | 3.10 MiB | boards without text: 3 pp. (6, 8, 9); the quote of the day is a raster picture (p. 2); slides printed: 6 |
| `ode25_26_lecture_15_notes.pdf` | `Lec15.pdf` | 35 | partial | 12.13 MiB | boards without text: 12 pp. (9, 12–14, 17, 19, 21, 22, 25, 27, 28, 34); date and quote as in Lec14 ⟦S-L15P01⟧; slides printed: 23 |
| `ode25_26_lecture_16_notes.pdf` | `Lec16.pdf` | 17 | partial | 7.61 MiB | boards without text: 10 pp. (7–16); the header says “Ch. 3” while the numbering is 4.5.x ⟦S-L16P04⟧; slides printed: 7 |

Total for part 2: **124 PDF pages**, 53 handwritten boards, 71 typeset slides (some with handwritten insertions). There are no rotated or upside-down pages. Dates on the title slides: L10 — 06.11.2025, L11 — 13.11.2025 (both files), L12 — 20.11.2025, L13 — 04.12.2025, L14 — 11.12.2025, L15 — 11.12.2025, L16 — 18.12.2025.

Lecture 11 was published as two files, so the normalized names are `Lec11a.pdf` (part 1) and `Lec11b.pdf` (part 2): this way the file number matches the lecture number, and `Lec12` … `Lec16` are not shifted. **The names are fixed** and never change again.

Transcriptions: `Sources/Text/Lec10-en.md`, `Lec11a-en.md`, `Lec11b-en.md`, `Lec12-en.md` … `Lec16-en.md` (one section `## Slide N … ^sN` per PDF page). The part 2 figures are in `Источники/Рисунки/` (see [[README|README]]).

### Non-PDF files of part 2

| File | Size | How it is used |
|---|---:|---|
| `Вопросы к экзамену.docx` | 18.7 KiB | The verbatim list of exam questions titled “Exam questions (NMM-24, 3rd semester). Differential equations”: 63 items of Word automatic numbering (1–63). Used at stage 3 with the original numbering; the file itself is not copied into the repository, the list is transferred to `Exam/`. |
