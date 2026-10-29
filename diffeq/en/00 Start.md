---
type: start
part: [1, 2]
lectures: "1-16"
slides: 275
status: "stages 1–3 completed (both parts)"
tags: [diffeq, navigation]
---
# Differential equations — knowledge base

An Obsidian vault for the course by D. E. Apushkinskaya (RUDN), autumn 2025. **Both parts of the archive** are processed: lectures 1–16 (lecture 11 in two files `Lec11a`/`Lec11b`), 275 PDF pages. The exam is written, 63 questions.

> [!tip] Languages and extras
> - Editions: [[00 Старт|Русский]] · **English** (this one) · [[00 Inicio|Español]]. The GitHub view of the whole vault is the `diffeq-github/` folder at the root of the repository.
> - [[Glossary]] — the terms in three languages; [[Notation and conventions]] — slide references, markers, abbreviations, the two views.
> - [[Practice — contents|Practice]] — 114 practice problems with sympy-checked answers (added by Claude, not from the lectures).
> - This edition is a translation of the Russian vault; each exam answer keeps the Russian wording of the question as `original`.

> [!info] What the vault contains
> - **Sources.** 17 page-by-page transcriptions `Sources/Text/Lec01-en.md` … `Lec16-en.md`: one section `## Slide N — … ^sN` per PDF page, with the embed `![[LecNN.pdf#page=N&height=400]]`. Figures — [[README|README]], the inventory — [[Source manifest|MANIFEST]].
> - **Concepts** (117 notes, `Concepts/`): one notion per note; definitions, theorems, lemmas with the proofs from the slides, methods with algorithms. Every statement has a slide reference `([[LecNN.pdf#page=N|LN, sl. N]])`.
> - **Examples** (7 worked examples from the slides, `Examples/`).
> - **Issues register** — [[Issues register]] (62 `⟦ID⟧` markers); gaps in the evidence base — [[Gaps|Gaps]].

> [!warning] Important
> The PDFs are **not in the repository** (≈ 108 MiB for both parts, above the 50 MB limit). The embeds `![[LecNN.pdf#page=N]]` work only with local copies in `Источники/PDF/` — put `Lec01.pdf` … `Lec16.pdf` there (for the names see [[Source manifest|MANIFEST]]).
>
> The text layer of the original PDFs is garbled (Computer Modern fonts without a correct ToUnicode map), so the formulas in the `Concepts/` notes were checked against the page images. Obvious slips on the slides are fixed **and marked** with the marker `⟦ID⟧` together with the slide's version (user's decision of 28.10.2026); the transcriptions in `Sources/Text/` are left as on the slides.

## Lectures

| No. | Date | PDF pages | Topic | Transcription |
|---:|---|---:|---|---|
| 1 | 04.09.2025 | 20 | ODEs, solution, Cauchy problem, Peano, uniqueness, direction field | [[Lec01-en\|Lec01]] |
| 2 | 11.09.2025 | 24 | Isoclines, symmetric form, non-singular points, integral of an equation | [[Lec02-en\|Lec02]] |
| 3 | 18.09.2025 | 20 | Separated/separable variables, exact equations, integrating factor | [[Lec03-en\|Lec03]] |
| 4 | 25.09.2025 | 11 | Linear equations, the equivalent integral equation, Peano | [[Lec04-en\|Lec04]] |
| 5 | 02.10.2025 | 18 | Euler polygons, Arzelà–Ascoli, completion of the proof of Peano's theorem | [[Lec05-en\|Lec05]] |
| 6 | 02.10.2025 | 16 | Systems of DEs, vector and matrix norms, the Cauchy problem | [[Lec06-en\|Lec06]] |
| 7 | 16.10.2025 | 15 | Lipschitz condition, the Jacobian, Lipschitz continuity on compact sets | [[Lec07-en\|Lec07]] |
| 8 | 23.10.2025 | 13 | Picard's theorem, Picard approximations, factorial estimates | [[Lec08-en\|Lec08]] |
| 9 | 30.10.2025 | 14 | Convergence of the approximations, uniqueness, Gronwall's lemma | [[Lec09-en\|Lec09]] |
| 10 | 06.11.2025 | 14 | Uniqueness theorem, extension of solutions | [[Lec10-en\|Lec10]] |
| 11 (part 1) | 13.11.2025 | 7 | Complete solution, complete solution and a compact set | [[Lec11a-en\|Lec11a]] |
| 11 (part 2) | 13.11.2025 | 11 | LDE-$n$: definitions, existence and uniqueness | [[Lec11b-en\|Lec11b]] |
| 12 | 20.11.2025 | 14 | HLDE-$n$: the operator $L$, the Wronskian, FSS | [[Lec12-en\|Lec12]] |
| 13 | 04.12.2025 | 17 | General solution of an HLDE-$n$, Euler's method | [[Lec13-en\|Lec13]] |
| 14 | 11.12.2025 | 9 | ILDE-$n$, Lagrange's method | [[Lec14-en\|Lec14]] |
| 15 | 11.12.2025 | 35 | Linear systems: fundamental matrix, Lagrange's and Euler's methods | [[Lec15-en\|Lec15]] |
| 16 | 18.12.2025 | 17 | The Ostrogradsky–Liouville formula, an example of an inhomogeneous system | [[Lec16-en\|Lec16]] |

## Map of topics (dependencies)

```mermaid
flowchart TD
    subgraph G1["Chapter 1 — First-order ODEs"]
        A1["§1 Basic notions: solution, Cauchy problem, direction field"]
        A2["§2 Symmetric form, integral"]
        A3["§3 Integrable types"]
        A4["§4 Peano's theorem: Euler polygons, Arzelà–Ascoli"]
    end
    subgraph G2["Chapter 2 — Systems of DEs"]
        B1["§1–2 Normal systems, vector form, norms"]
        B3["§3 Lipschitz condition"]
        B4["§4 Picard's theorem"]
        B5["§5 Uniqueness, Gronwall's lemma"]
        B6["§6 Extension, complete solution"]
    end
    subgraph G3["Chapter 3 — Linear DEs of order n"]
        C1["§1 LDE-n: existence and uniqueness"]
        C2["§2 HLDE-n: operator L, Wronskian, FSS"]
        C3["§3 Euler's method"]
        C4["§4 ILDE-n, Lagrange's method"]
    end
    subgraph G4["Chapter 4 — Linear systems of DEs"]
        D1["§1 Existence and uniqueness"]
        D2["§2 Homogeneous systems, fundamental matrix"]
        D3["§3 Inhomogeneous systems, Lagrange's method"]
        D4["§4 Euler's method for systems"]
        D5["§5 Ostrogradsky–Liouville formula"]
    end
    A1 --> A2 --> A3
    A1 --> A4
    A4 -->|"Peano in Theorem 1.2.1"| A2
    A1 --> B1
    B1 --> B3 --> B4 --> B5 --> B6
    A4 -.->|"the same scheme: integral equation"| B4
    B4 --> C1
    B5 --> C1
    C1 --> C2 --> C3
    C2 --> C4
    B5 --> D1
    B6 --> D1
    D1 --> D2 --> D3
    D2 --> D4
    D2 --> D5
    C2 -.->|"special case: the Wronskian"| D5
    A3 -.->|"example n = 1"| D3
```

A detailed map of the concepts with arrows along `prereqs` — [[Course map.canvas|Course map.canvas]].

## How to choose a method

```mermaid
flowchart TD
    S{"What is given?"}
    S --> F{"First-order DE"}
    F -->|"m(x)dx + n(y)dy = 0"| M1["Separated variables: general integral ∫m(s)ds + ∫n(t)dt = C"]
    F -->|"m1(x)n1(y)dx + m2(x)n2(y)dy = 0"| M2["Separation of variables: divide by m2(x)n1(y), check m2 ≡ 0 and n1 ≡ 0"]
    F -->|"∂m/∂y = ∂n/∂x"| M3["Exact equation: u = ∫m(s,y)ds + ∫n(x0,t)dt"]
    F -->|"∂m/∂y ≠ ∂n/∂x"| M4["Integrating factor μ(x) or μ(y), then the exact equation"]
    F -->|"y' = p(x)y + q(x)"| M5["Linear: substitution y = u·v"]
    F -->|"qualitative picture"| M6["Direction field, method of isoclines"]
    S --> N{"LDE of order n"}
    N -->|"homogeneous, constant coefficients"| E1["Euler's method: roots of the characteristic polynomial"]
    N -->|"inhomogeneous, FSS known"| L1["Lagrange's method: a system for α'"]
    S --> Y{"Linear system"}
    Y -->|"dx/dt = Ax, A constant"| E2["Euler's method: eigenvalues and eigenvectors of A"]
    Y -->|"inhomogeneous, Φ known"| L2["Lagrange's method: φ = Φ ∫ Φ⁻¹Q dt"]
```

Method notes: [[Equation with separated variables]] · [[Separation of variables]] · [[Solving an exact equation]] · [[Integrating factor method]] · [[Solving a first-order linear equation]] · [[Method of isoclines]] · [[Euler's method]] · [[Lagrange's method]] · [[Euler's method for linear systems]] · [[Lagrange's method for linear systems]].

## Notes by type

| Type | Count | Examples |
|---|---:|---|
| `definition` | 54 | [[Cauchy problem]], [[Direction field]], [[Lipschitz condition]], [[Fundamental system of solutions]], [[Fundamental matrix]] |
| `theorem` | 36 | [[Peano's theorem]], [[Picard's theorem]], [[Uniqueness theorem]], [[Theorem on properties of the Wronskian]], [[Ostrogradsky–Liouville formula]] |
| `lemma` | 15 | [[Gronwall's lemma]], [[Arzelà–Ascoli lemma]], [[Lemma on the estimate of Picard iterates]], [[Lemma on differentiating a determinant]] |
| `method` | 9 | [[Euler's method]], [[Lagrange's method]], [[Integrating factor method]] |
| `property` | 3 | [[Vector norms]], [[Matrix norm]], [[Mechanical interpretation of a normal system]] |
| `example` | 7 | [[Example — non-uniqueness for y′ = 2√y]], [[Example — system with matrix ((1, 2), (2, 1)) and right-hand side (eᵗ, 0)]] |

Statuses: `verified` — 117, `needs-check` — 7 (notes with open markers).

## Exam

- [[Study plan|Study plan]] — a checklist of all 63 questions by day, with times and notes on gaps.
- [[Coverage|Coverage]] — the matrices “slide → concepts → questions” and “question → slides”.
- [[Gaps|Gaps]] — what is not on the slides (by concept and by question), confidence of the answers.
- [[Cheat sheet|Cheat sheet]] and [[Checklist|Checklist]] — short revision and self-check.
- Flashcards `question::answer` — the `## Flashcards` section in every answer (Spaced Repetition plugin, tag `#flashcards/ode`).

**Chapter 1:** [[Q01 First-order ODE, solution, integral curve, Cauchy problem|Q01]] · [[Q02 Existence and uniqueness theorems, singular, general and particular solutions|Q02]] · [[Q03 Direction field|Q03]] · [[Q04 Direction field elements and integral curves, method of isoclines|Q04]] · [[Q05 Equation in symmetric form, Cauchy problem, singular point|Q05]] · [[Q06 Existence and uniqueness for equations in symmetric form|Q06]] · [[Q07 Integral and smooth integral|Q07]] · [[Q08 Equations with separated variables|Q08]] · [[Q09 Separable equations|Q09]] · [[Q10 Exact equations|Q10]] · [[Q11 Integrating factor|Q11]] · [[Q12 First-order linear equation|Q12]] · [[Q13 Peano's theorem and the lemma on the equivalent integral equation|Q13]] · [[Q14 Beginning of the proof of Peano's theorem|Q14]] · [[Q15 Euler polygons and the lemma on their properties|Q15]] · [[Q16 Lemma on the inequality for Euler polygons|Q16]] · [[Q17 Uniform boundedness, equicontinuity, Arzelà–Ascoli lemma|Q17]] · [[Q18 Uniform boundedness and equicontinuity of Euler polygons|Q18]] · [[Q19 Completion of the proof of Peano's theorem|Q19]]

**Chapter 2:** [[Q20 Normal systems and their relation to ODEs of order m|Q20]] · [[Q21 Mechanical interpretation of a normal system|Q21]] · [[Q22 Vector form of a normal system, norms, vector functions|Q22]] · [[Q23 Lipschitz condition and local Lipschitz condition|Q23]] · [[Q24 Criterion of local Lipschitz continuity|Q24]] · [[Q25 Theorem on Lipschitz functions on compact sets|Q25]] · [[Q26 Picard's theorem and the beginning of its proof|Q26]] · [[Q27 Lemma on properties of Picard iterates|Q27]] · [[Q28 Lemma on the estimate of Picard iterates|Q28]] · [[Q29 Lemma on uniform convergence of Picard iterates|Q29]] · [[Q30 Completion of the proof of Picard's theorem|Q30]] · [[Q31 Uniqueness point and uniqueness domain|Q31]] · [[Q32 Gronwall's lemma|Q32]] · [[Q33 Uniqueness theorem|Q33]] · [[Q34 Existence and uniqueness theorem|Q34]] · [[Q35 Extension of solutions|Q35]] · [[Q36 Conditions for extending a solution beyond a point|Q36]] · [[Q37 Theorem on existence of a complete solution|Q37]] · [[Q38 Theorem on a complete solution and a compact set|Q38]]

**Chapter 3:** [[Q39 Higher-order linear ODEs, basic definitions|Q39]] · [[Q40 Existence and uniqueness theorem for LDE-n|Q40]] · [[Q41 Properties of the operator L|Q41]] · [[Q42 Wronskian|Q42]] · [[Q43 Theorem on properties of the Wronskian|Q43]] · [[Q44 Fundamental system of solutions and the theorem on its existence|Q44]] · [[Q45 Theorem on the general solution of an HLDE-n|Q45]] · [[Q46 Characteristic polynomial and its roots|Q46]] · [[Q47 Quasi-monomials and their linear independence|Q47]] · [[Q48 Real fundamental system|Q48]] · [[Q49 Justification of Euler's method|Q49]] · [[Q50 General solution of an ILDE-n|Q50]] · [[Q51 Justification of Lagrange's method|Q51]]

**Chapter 4:** [[Q52 Existence and uniqueness of solutions of a linear system|Q52]] · [[Q53 Theorem on the solution set of a homogeneous linear system|Q53]] · [[Q54 Theorem on properties of solutions of a homogeneous linear system|Q54]] · [[Q55 Existence of a fundamental matrix|Q55]] · [[Q56 General solution of a homogeneous linear system|Q56]] · [[Q57 General form of a fundamental matrix|Q57]] · [[Q58 Theorem on properties of the fundamental matrix|Q58]] · [[Q59 General solution of an inhomogeneous linear system|Q59]] · [[Q60 Justification of Lagrange's method for linear systems|Q60]] · [[Q61 Justification of Euler's method for linear systems|Q61]] · [[Q62 Lemma on differentiating a determinant|Q62]] · [[Q63 Ostrogradsky–Liouville formula|Q63]]

## Stages

1. **Stage 1 — sources (done, both parts).** Page-by-page transcription, figures, issues register.
2. **Stage 2 — atomic notes (done).** `Concepts/`, `Examples/`, the map of topics above, [[Course map.canvas|canvas]]. All formulas were checked against the page images.
3. **Stage 3 — written answers (done).** The 63 notes `Questions/Q01 … Q63` are assembled by embedding the blocks `![[Concept#^def]]`, `![[Concept#^thm]]`, `![[Concept#^proof]]`; the study materials are in the “Exam” section above.

Templates: [[Slide template|slide]] · [[Concept template|concept]] · [[Theorem template|theorem]] · [[Method template|method]] · [[Example template|example]] · [[Question template|question]] (the template folder is set in `.obsidian/templates.json`). Graph: colours by chapter (tags `ode/…`), questions red, examples orange, sources grey (`.obsidian/graph.json`).

See also [[Issues register]], [[Source manifest|MANIFEST]].
