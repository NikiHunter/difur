# DIFUR — Differential Equations / Дифференциальные уравнения / Ecuaciones diferenciales

A trilingual knowledge base for the ordinary differential equations course by D. E. Apushkinskaya (RUDN, autumn 2025): slide-by-slide transcriptions of all 16 lectures (275 PDF pages), 117 concept notes, 63 written exam answers and 114 practice problems with sympy-checked answers. Every statement links to the slide it comes from.

## Start here

| | Русский | English | Español |
|---|---|---|---|
| Start page | [00 Старт](<diffeq-github/ru/00 Старт.md>) | [00 Start](<diffeq-github/en/00 Start.md>) | [00 Inicio](<diffeq-github/es/00 Inicio.md>) |
| Exam: 63 answers, study plan | [План подготовки](<diffeq-github/ru/Экзамен/План подготовки.md>) | [Study plan](<diffeq-github/en/Exam/Study plan.md>) | [Plan de estudio](<diffeq-github/es/Examen/Plan de estudio.md>) |
| Cheat sheet | [Шпаргалка](<diffeq-github/ru/Экзамен/Шпаргалка.md>) | [Cheat sheet](<diffeq-github/en/Exam/Cheat sheet.md>) | [Hoja de fórmulas](<diffeq-github/es/Examen/Hoja de fórmulas.md>) |
| Glossary (all terms, three languages) | [Глоссарий](<diffeq-github/ru/Глоссарий.md>) | [Glossary](<diffeq-github/en/Glossary.md>) | [Glosario](<diffeq-github/es/Glosario.md>) |
| Practice: 114 problems | [Практикум](<diffeq-github/ru/Практикум/Практикум — оглавление.md>) | [Practice](<diffeq-github/en/Practice/Practice — contents.md>) | [Práctica](<diffeq-github/es/Práctica/Práctica — índice.md>) |
| Filippov (129 worked problems) | [Филиппов](<diffeq-github/ru/Филиппов/Филиппов — оглавление.md>) | [Filippov](<diffeq-github/en/Filippov/Filippov — contents.md>) | [Filippov](<diffeq-github/es/Filippov/Filippov — índice.md>) |
| Slide transcriptions | [MANIFEST](<diffeq-github/ru/Источники/MANIFEST.md>) | [Source manifest](<diffeq-github/en/Sources/Source manifest.md>) | [Manifiesto de fuentes](<diffeq-github/es/Fuentes/Manifiesto de fuentes.md>) |
| Notation, markers, abbreviations | [Обозначения](<diffeq-github/ru/Обозначения и соглашения.md>) | [Notation](<diffeq-github/en/Notation and conventions.md>) | [Notación](<diffeq-github/es/Notación y convenciones.md>) |
| Issues found in the slides | [ISSUES](<diffeq-github/ru/ISSUES.md>) | [Issues register](<diffeq-github/en/Issues register.md>) | [Registro de incidencias](<diffeq-github/es/Registro de incidencias.md>) |

## Handwritten ODE course for 2026–2027

The [Russian course](<diffeq-github/ru/Альтернативный курс/Альтернативный курс ОДУ.md>) follows the supplied handwritten lectures. It includes worked examples, practice with answers and coverage of all [30 oral exam questions](<diffeq-github/ru/Альтернативный курс/Устный экзамен по ОДУ 2026–2027.md>). The [source index](<diffeq-github/ru/Альтернативный курс/Рукописный курс — источники.md>) links 65 photo-checked transcriptions and records uncertain readings.

## RUDN assessments for 2026–2027

- [КР1 и подготовка к пересдаче](<diffeq-github/ru/Контрольные/КР1 — оглавление.md>) includes the official sample, the supplied variant and three new practice variants with worked solutions.
- [КР2 и тренировочные варианты](<diffeq-github/ru/Контрольные/КР2 — оглавление.md>) includes the official sample and three practice variants for higher-order equations, boundary-value problems and systems.
- All 150 individual assignments have worked solutions in [Russian](<diffeq-github/ru/ИДЗ/ИДЗ — оглавление.md>), [English](<diffeq-github/en/Assignments/Assignments — contents.md>) and [Spanish](<diffeq-github/es/Tareas/Tareas — índice.md>).

Run the assessment and Filippov solution checks with Python and SymPy. [Check script](scripts/check_solutions.py)

## Two views: Obsidian and GitHub

The same notes exist twice, each in the form its viewer renders best:

| | [`diffeq/`](diffeq/) — Obsidian vault (the source) | [`diffeq-github/`](diffeq-github/) — GitHub view (generated) |
|---|---|---|
| How to open | Obsidian → **Open folder as vault** → `diffeq` | browse this repository |
| Links | `[[wikilinks]]` to notes, headings and `^block` ids: hover preview, backlinks, graph, canvas | relative links and anchors; embedded blocks are expanded in place |
| Formulas | `$...$` and `$$...$$` | `` $`...`$ `` and ```` ```math ```` (otherwise GitHub's Markdown pass eats the backslash in `\{`, `\,` and `\\` and reads `a<b>c` as HTML) |
| Definitions and theorems | callouts `[!definition]`, `[!theorem]`, `[!lemma]`, … | blockquotes with a bold label |
| Proofs, folded solutions | `[!proof]-`, `[!tip]-` callouts | `<details>` blocks |
| Slides | `![[LecNN.pdf#page=N]]` embeds of the local PDFs | links to the matching transcription section |

`diffeq/` is the source of both. After editing it, rebuild the generated parts:

```bash
python3 scripts/build_practice.py   # check the practice answers with sympy, then write the notes
python3 scripts/build_glossary.py   # the trilingual glossary
python3 scripts/build_canvas.py     # the course-map canvases
python3 scripts/build_views.py      # the GitHub view
```

Never edit `diffeq-github/` by hand.

## What is included

Each language tree (`diffeq/ru`, `diffeq/en`, `diffeq/es`) has the same structure:

- **Transcriptions** — one section per PDF page, with the page embedded, the typed text, the handwritten boards transcribed by hand, and `⟦ID⟧` markers on every doubtful place.
- **Concepts** (117 notes) — one definition, theorem, lemma or method per note, each paragraph with a slide reference; proofs from the boards; gaps on the slides are marked, never filled in silently.
- **Examples** (7) — the worked examples from the slides.
- **Exam** — 63 answers in the exam numbering (answer in 30 seconds, detailed answer built from embedded concept blocks, outline, typical mistakes, flashcards), a study plan, the coverage matrix slide → concepts → questions, the list of gaps, a cheat sheet and a checklist.
- **Issues register** — 62 markers with the decision for each: obvious slips are fixed and marked, the slide's version is shown next to the fix.
- **Practice** — 114 problems in 20 topics; see below.
- **Glossary**, **notation guide**, **course-map canvas** and note **templates**.

Russian is the source language. The English and Spanish trees are complete translations: formulas, block ids and slide references are identical, so every note points to the same PDF pages. The exam is in Russian, so each translated answer keeps the Russian wording of its question as the `original` property.

```mermaid
flowchart LR
    S[Slides and boards] --> T[Transcriptions]
    T --> C[Concept notes]
    C --> Q[63 exam answers]
    C --> P[Practice problems]
    Q --> E[Study plan, coverage, gaps]
```

## Practice problems

The 114 problems (`Практикум/`, `Practice/`, `Práctica/`) were written for this vault in the style of A. F. Filippov's problem book and similar collections; none is copied from a book. They are tagged `added-by-claude`, and the three topics outside the lectures (homogeneous and Bernoulli equations, undetermined coefficients) say so. `scripts/build_practice.py` substitutes every answer back into its equation and initial conditions with sympy before it writes the notes; `--check` fails on a wrong answer.

## Lecture PDFs

The PDFs (≈ 108 MiB) are **not in the repository** (`diffeq/Источники/PDF/` is ignored by Git). To see the slide embeds in Obsidian, put `Lec01.pdf` … `Lec16.pdf` (lecture 11 is `Lec11a.pdf` and `Lec11b.pdf`) into that folder; the manifest maps the original file names to these names. Everything else works without them.

## Quality checks

```bash
python3 scripts/check_vault.py --katex DIR   # DIR contains node_modules/katex; omit --katex to skip rendering
python3 scripts/build_views.py --check
python3 scripts/build_canvas.py --check
python3 scripts/build_glossary.py --check
python3 scripts/build_practice.py --check
python3 -m unittest discover -s scripts
```

They check that every wikilink resolves to a note, heading or block and every PDF link stays within the page count; that note names are unique; that the YAML parses and the math delimiters balance (and, with `--katex`, that every formula renders); that every `⟦ID⟧` marker has a row in its language's register and vice versa; that every paragraph of a concept note or answer cites a slide; that the English and Spanish trees match the Russian one note by note (ids, types, block ids, slide references); that the generated GitHub view, canvases, glossary and practice notes are up to date; and that every practice answer satisfies its equation.

Requirements: Python 3.10+ with PyYAML and sympy; PyMuPDF is optional (page counts from the local PDFs), Node.js with KaTeX only for `--katex`.

## References and authorship

See [recommended references](REFERENCES.md) for textbooks and problem books, and [authorship](AUTHORS.md) for credits.
