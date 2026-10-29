---
type: issues-register
part: [1, 2]
lectures: "1-16"
slides: 275
markers: 62
decisions: 2026-10-28
status: open
---
# Issues register of the source (part 1)

> [!summary] Summary for both parts (updated when part 2 was imported)
> | Part | Lectures | PDF pages | Markers | By type |
> |---|---|---:|---:|---|
> | 1 | 1–9 | 151 | 28 | see the part 1 table below |
> | 2 | 10–16 | 124 | 23 | `T` 8, `A` 7, `M` 4, `S` 4 |
> | stage 2 | check of 1–16 against the renderings | — | 11 | `T` 8, `A` 1, `M` 1, `S` 1 |
>
> The most markers in part 2: `Lec15` (6), `Lec10` (5). The part 2 section is [[#Part 2 (lectures 10–16)]].
>
> **User's decision (28.10.2026):** obvious fixes are adopted and marked — see [[#Stage 2 — check against the renderings and decisions]]. Result for the 62 markers: 46 resolved, 12 open, 4 closed without a fix.

The register covers only the **first part of the archive** (lectures 1–9, 151 PDF pages). Every doubtful place in the transcription is marked `ID`; all markers are listed below. A marker is not a claim but an **invitation to check the original PDF**: in each section of `Text/LecNN.md` the embed `![[LecNN.pdf#page=N&height=400]]` stands right below the heading.

## Notation

| Prefix | Meaning |
|---|---|
| `A` | ambiguity of a handwritten word or symbol |
| `F` | a formula garbled by text extraction and restored from the rendering |
| `U` | the page is upside down / mirrored in the PDF |
| `S` | a discrepancy in notation or numbering, or a misprint in the source |
| `G` | a gap: the page has no text |

## Systemic problems of the source

1. **CM fonts without a correct ToUnicode map.** The text layer of the typeset slides is garbled: `⇢` instead of `⊂`, `!` instead of `→`, `8` instead of `∀`, `9` instead of `∃`, `⌘` instead of `≡`, `↵` instead of `α`, `@` instead of `∂`, `6=` instead of `≠`, `!!!!` around determinants and absolute values. Fractions, limits of integration, exponents, determinants and matrices fall apart during extraction. Therefore **all formulas on the typeset slides were checked against the page rendering**, not against the text layer; the 16 most important pages are listed in the “Verified formulas” section below. The remaining restorations are marked `F-…`. See `⟦S-L05P08⟧`, `⟦S-L03P00⟧`, `⟦S-L02P07⟧`.
2. **Handwritten boards (57 pages)** have no text layer — they are vector curves. All 57 were transcribed by hand from the renderings; boards with illegible places got `A`/`F` markers.
3. **Upside-down pages.** `⟦U-L02P22⟧`, `⟦U-L02P23⟧`, `⟦U-L03P17⟧`–`⟦U-L03P20⟧`, `⟦U-L07P06⟧`: the handwriting is inverted in the PDF (upside down/mirrored). The transcription was made from alternative renderings, but the accuracy of individual symbols is lower than usual. If possible, open the embedded PDF and check.
4. **Numbering.** The slide number in the transcription = the physical page number of the PDF. The printed counter `k / M` does not match it because the boards are inserted between the typeset slides. For lecture 3 the counter (12) is one more than the number of typeset slides (11) — `⟦S-L03P00⟧`.
5. **Dates.** Lectures 5 and 6 bear the same date — October 2, 2025. This may be a misprint in the source; no corrections were made.
6. **The PDFs are not published.** The 9 files of part 1 take ~57.7 MiB; the user forbade publishing them. The folder `Источники/PDF/` is added to `.gitignore`, and the embeds `![[LecNN.pdf#page=N&height=400]]` work only when local copies are present. After cloning the vault, the PDFs must be put in place by hand.
7. **Part 2 and the exam questions were not processed** on the user's explicit instruction. The list of questions `Вопросы к экзамену.docx` is in the second archive and has not been read yet; stage 3 (written answers) is postponed. See [[Gaps|Gaps]].

## Register of markers

| ID | Type | Where | Description | Status |
|---|---|---|---|---|
| `⟦A-L01P04⟧` | ambiguity | [[Lec01-en#^s4|L01 p.04]] | Handwritten diagram “what is an equation”: an illegible word in the definition; a cautious reading is given. | open |
| `⟦A-L01P05⟧` | ambiguity | [[Lec01-en#^s5|L01 p.05]] | The ODE/PDE split: the abbreviations on the board are read tentatively. | open |
| `⟦A-L01P13⟧` | ambiguity | [[Lec01-en#^s13|L01 p.13]] | Example of failure of uniqueness: the exponent in the equation on the board is ambiguous. | open |
| `⟦F-L03P06⟧` | formula / extraction | [[Lec03-en#^s6|L03 p.06]] | The formula of the smooth integral on the board; the lower limits of integration are read from the meaning. | open |
| `⟦F-L04P08⟧` | formula / extraction | [[Lec04-en#^s8|L04 p.08]] | The text layer has f(x, φ(s)) instead of the expected f(s, φ(s)); restored from Lemma 1.4.1. | open |
| `⟦F-L04P11⟧` | formula / extraction | [[Lec04-en#^s11|L04 p.11]] | In the handwriting the smoothness class of φ in item 1 is read as C¹(G); the superscript is illegible. | open |
| `⟦F-L05P09⟧` | formula / extraction | [[Lec05-en#^s9|L05 p.09]] | The intermediate inequalities in the base of induction of Lemma 1.4.2 are reconstructed. | open |
| `⟦F-L05P10⟧` | formula / extraction | [[Lec05-en#^s10|L05 p.10]] | The estimate of the integral in the induction step of Lemma 1.4.2 is reconstructed. | open |
| `⟦F-L05P16⟧` | formula / extraction | [[Lec05-en#^s16|L05 p.16]] | The final words of the board (“equicontinuity”) are read from the meaning. | open |
| `⟦F-L05P17⟧` | formula / extraction | [[Lec05-en#^s17|L05 p.17]] | The convergence arrows and the “±” signs in the computation are reconstructed. | open |
| `⟦F-L05P18⟧` | formula / extraction | [[Lec05-en#^s18|L05 p.18]] | The three terms in the final estimate are reconstructed from the handwriting. | open |
| `⟦F-L07P08⟧` | formula / extraction | [[Lec07-en#^s8|L07 p.08]] | The norm ‖∂f/∂x‖≤M and the constant L=n·M are reconstructed. | open |
| `⟦F-L08P02⟧` | formula / extraction | [[Lec08-en#^s2|L08 p.02]] | The parody formula in the “quote of the day” is typeset in rare fonts and cannot be restored; the literal output of the extractor is kept. | open |
| `⟦F-L08P10⟧` | formula / extraction | [[Lec08-en#^s10|L08 p.10]] | The limits of integration in the estimate of φ_{m+1} are reconstructed. | open |
| `⟦F-L08P12⟧` | formula / extraction | [[Lec08-en#^s12|L08 p.12]] | The factorial estimate of Lemma 2.4.3 is reconstructed from the handwriting. | open |
| `⟦F-L09P10⟧` | formula / extraction | [[Lec09-en#^s10|L09 p.10]] | The final estimate of the difference of the integrals is reconstructed. | open |
| `⟦F-L09P14⟧` | formula / extraction | [[Lec09-en#^s14|L09 p.14]] | The exponent in Gronwall's lemma is reconstructed. | open |
| `⟦G-L06P04⟧` | gap | [[Lec06-en#^s4|L06 p.04]] | The page contains no extractable text (an empty title slide). | open |
| `⟦S-L02P07⟧` | notation discrepancy | [[Lec02-en#^s7|L02 p.07]] | On the board the equations of the symmetric form are labelled (1.2.1.a)/(1.2.1.b), on the typeset slides (1.2.2)/(1.2.3). | open |
| `⟦S-L03P00⟧` | notation discrepancy | [[Lec03-en|L03 header]] | The footer counter is 12 with 11 typeset slides (20 pages minus 9 boards). | open |
| `⟦S-L05P08⟧` | notation discrepancy | [[Lec05-en#^s8|L05 p.08]] | h=min{a,b/m} on the typeset slide versus M=max|f| above and b/M on the board; probably a misprint. | open |
| `⟦U-L02P22⟧` | upside-down page | [[Lec02-en#^s22|L02 p.22]] | The last line of the board is upside down in the PDF; restored from the context. | open |
| `⟦U-L02P23⟧` | upside-down page | [[Lec02-en#^s23|L02 p.23]] | The whole page is upside down in the PDF; transcribed from an alternative rendering, some symbols uncertain. | open |
| `⟦U-L03P17⟧` | upside-down page | [[Lec03-en#^s17|L03 p.17]] | The page is upside down in the PDF; the proof of Theorem 1.3.4 is restored from the rendering. | open |
| `⟦U-L03P18⟧` | upside-down page | [[Lec03-en#^s18|L03 p.18]] | The page is upside down in the PDF; the terms crossed out by the author are omitted. | open |
| `⟦U-L03P19⟧` | upside-down page | [[Lec03-en#^s19|L03 p.19]] | The page is upside down in the PDF; the intermediate computations are restored from the meaning. | open |
| `⟦U-L03P20⟧` | upside-down page | [[Lec03-en#^s20|L03 p.20]] | The page is upside down in the PDF; the signs in the denominators of the special cases need checking. | open |
| `⟦U-L07P06⟧` | upside-down page | [[Lec07-en#^s6|L07 p.06]] | The page is upside down in the PDF; the refresher on the Jacobian matrix is restored from the rendering. | open |

## Verified formulas

The following pages were checked against a 1.6× visual rendering, and their formulas are written in the transcription in corrected form (unlike the “raw” output of the extractor):

| Page | What was checked |
|---|---|
| L02 p.4, 10, 12, 19 | Theorem 1.1.3 (`⇕`), Theorems 1.2.1, 1.2.2, Definitions 1.2.5–1.2.6 with the determinant |
| L03 p.5, 7, 14, 16 | the integral `U(x,y)=∫_{x₀}^x m(s)ds+∫_{y₀}^y n(t)dt`, division by `m₂(x)n₁(y)`, both formulas for `u(x,y)`, Theorem 1.3.4 on the integrating factor |
| L04 p.4, 9 | the general-solution formula of a linear ODE and the Cauchy-problem formula; Lemma 1.4.1 |
| L05 p.7, 8, 15 | the piecewise formula of the Euler polygon, `R`, `M=max_R|f|`, `h=min{a,b/M}`, Lemma 1.4.5 |
| L06 p.10, 12 | `‖x‖`, `|x|`, `(1/√m)‖x‖≤|x|≤‖x‖`; matrices `A(m×n)`, `B(n×k)`, `C=AB`, `c_ij=Σ a_ip b_pj`, `|c_ij|≤n‖A‖‖B‖` |
| L09 p.12 | Gronwall's lemma 2.5.1: `0≤u(t)≤λ+μ|∫_{t₀}^t u(s)ds| ⇒ u(t)≤λe^{μ|t−t₀|}` |

## What was left outside this part

> [!note] Update after importing part 2
> Lectures 10–16 and `Вопросы к экзамену.docx` have been processed — see [[#Part 2 (lectures 10–16)]]. The items below describe the state at the end of part 1.

- Lectures 10–16 (the second archive) were not extracted or read.
- `Вопросы к экзамену.docx` was not read.
- Stage 2 (atomic `Concepts/` and `Examples/` notes) and stage 3 (written answers in `Questions/` with embedded blocks) **had not started**; the user asked to finish the first part first.

See also [[Source manifest|MANIFEST]], [[00 Start|Start]], [[Course map.canvas|Course map]].

---

# Part 2 (lectures 10–16)
This register covers the **second part of the archive**: 8 PDFs (lecture 11 in two files `Lec11a`/`Lec11b`), **124 pages**. The markers continue the scheme of part 1 (`⟦Type-LNNPmm⟧`, where `mm` is the PDF page; `00` refers to the whole file).
## Additional prefixes of part 2

| Prefix | Meaning |
|---|---|
| `T` | a probable misprint in the source (an index, a limit, a sign in the text) |
| `M` | a mathematical inconsistency or a missing step |

Prefixes `A` and `S` are as in part 1. Part 2 has no unreadable places (`U` in the sense of “unreadable”) and no problematic figures: all 53 handwritten boards were read from the renderings, and there are no upside-down pages.
## Summary of part 2
| Type | Count |
|---|---:|
| `A` | 7 |
| `M` | 4 |
| `S` | 4 |
| `T` | 8 |

| File | Markers |
|---|---:|
| `Lec15` | 6 |
| `Lec10` | 5 |
| `Lec11b` | 3 |
| `Lec12` | 3 |
| `Lec16` | 3 |
| `Lec14` | 2 |
| `Lec13` | 1 |

Most problems are in [[Lec15-en|Lec15]] (notation for matrices and eigenvectors) and [[Lec10-en|Lec10]] (indices in the proofs of Theorems 2.5.1 and 2.6.1). A systemic feature of part 2 is the same distortion of the text layer by CM fonts as in part 1; **all formulas of part 2 were checked against the page images**, not against the text layer.
## Register of part 2 markers

The column “My decision” is filled in according to the user's decision of 28.10.2026: **obvious fixes (confidence “high”) are adopted and marked** — the `Concepts/` and `Examples/` notes and the answers use the corrected version with the marker `⟦ID⟧` and a `[!warning]` callout that also shows the slide's version; the transcriptions in `Sources/Text/` are left as on the slides. Non-obvious places (confidence “medium”) remain open, and the notes show both versions.
| ID | Slide | Type | As written | Alternatives | What is doubtful | Confidence | Status | My decision |
|---|---|---|---|---|---|---|---|---|
| `⟦T-L10P00⟧` | [[Lec10-en\|Lec10 p.00]] | `T` | the footer “lecture 9” on all typeset slides | “lecture 10” | the title slide says “lecture 10”, date 06.11.2025; the footer says “lecture 9” | high | resolved | adopted: “lecture 10” (the footer is a misprint) |
| `⟦T-L10P05⟧` | [[Lec10-en#^s5\|Lec10 p.05]] | `T` | $\varphi_2(t)=x_0+\int_{t_0}^t f(s,\varphi(s))ds$; $(t,\varphi(t))\in U$ | $\varphi_2(s)$; $\varphi_1$/$\varphi_2$ | the index of the solution is missing under the integral and in the membership conditions $U$ | high | resolved | adopted: $\varphi_2(s)$, $(t,\varphi_1(t))$, $(t,\varphi_2(t))$ — [[Uniqueness theorem]] |
| `⟦A-L10P11⟧` | [[Lec10-en#^s11\|Lec10 p.11]] | `A` | “since $(t,\psi(t))\in G\ \forall t\in(a,b) \Rightarrow (b,\psi(b))\in G$” | $\forall t\in(a,b_1)$ | the point $b$ does not belong to $(a,b)$; the conclusion follows from line 3 of the board | medium | open | left as on the board; the note explains |
| `⟦A-L10P12⟧` | [[Lec10-en#^s12\|Lec10 p.12]] | `A` | “$\varphi_1$ is a solution of the Cauchy problem with initial data $(b,\beta)$ on $(a,b_2)\ni b$”; “$f\in C(a,b_2)$” | $(b-\delta,b_2)$; $f\in C(G)$ | the interval of existence $\varphi_1$ and the domain of continuity $f$ are written inaccurately | medium | open | left as on the board; the note explains |
| `⟦T-L10P13⟧` | [[Lec10-en#^s13\|Lec10 p.13]] | `T` | “It remains to check $(b,b_1)$”, “On $(b,b_1)$” | $(b,b_2)$ | the extension was built on $[b,b_2)$ on the previous board | high | resolved | adopted: $(b,b_2)$ — [[Necessary and sufficient conditions for extending a solution]] |
| `⟦M-L11bP05⟧` | [[Lec11b-en#^s5\|Lec11b p.05]] | `M` | $p_i\in C([a,b])$; the solution on $(\alpha,\beta)$; the theorem on $(a,b)$ | a single interval $(a,b)$; $q\in C$ | the intervals in Definitions 3.1.1–3.1.2 and Theorem 3.1.1 are inconsistent; the continuity of $q$ is not stated | medium | open | left as on the slide; the inconsistency is noted in [[Linear ODE of order n]] |
| `⟦T-L11bP07⟧` | [[Lec11b-en#^s7\|Lec11b p.07]] | `T` | $\varphi^{(n-1)}(t_0)=x_0^{(n_1)}$ | $x_0^{(n-1)}$ | a misprint in the superscript | high | resolved | adopted: $x_0^{(n-1)}$ — [[Cauchy problem for an LDE-n]] |
| `⟦T-L11bP09⟧` | [[Lec11b-en#^s9\|Lec11b p.09]] | `T` | $\dfrac{dy_n}{dt}=-p_n(t)y_1-\dots-p_n(t)y_n+q(t)$ | $-p_1(t)y_n$ | contradicts the last row of the matrix $\mathbb{P}(t)$ on the same board | high | resolved | adopted: $-p_1(t)y_n$ — [[Existence and uniqueness theorem for LDE-n]] |
| `⟦S-L12P04⟧` | [[Lec12-en#^s4\|Lec12 p.04–08]] | `S` | header: the subsection title overlaps the edge, “(ОЛДУ-$n$)” is visible | — | the subsection title in the header is unreadable; the text has “§2. Homogeneous linear equation of order $n$” | high | resolved | adopted: the title “§2. Homogeneous linear equation of order $n$” |
| `⟦S-L12P05⟧` | [[Lec12-en#^s5\|Lec12 p.05 (and Lec13)]] | `S` | “ОЛДУ-$n$”, “ОДЛУ-$n$”, “ЛОДУ-$n$” | one notation | three abbreviations for a homogeneous linear DE of order $n$ | high | resolved | adopted: the notes use one abbreviation (HLDE-$n$ in this translation), slide quotations stay as they are |
| `⟦T-L12P10⟧` | [[Lec12-en#^s10\|Lec12 p.10]] | `T` | “(since $\|C_1\|+\dots+\|C_n\|\ge0$)” | $\neq 0$ | on slide 9 the same condition is written as $\neq0$ | high | resolved | adopted: $\neq0$ — [[Theorem on properties of the Wronskian]] |
| `⟦A-L13P08⟧` | [[Lec13-en#^s8\|Lec13 p.08]] | `A` | Lemma 3.3.2: the root $\lambda_0$, the functions $e^{\lambda t},\dots,t^{m-1}e^{\lambda t}$; that $a_i$ are constant is not stated | $e^{\lambda_0 t},\dots$ | the index of the root is missing; “constant coefficients” appears only in the lecture goal | medium | open | left as on the slide; the notes show both forms |
| `⟦A-L14P03⟧` | [[Lec14-en#^s3\|Lec14 p.03]] | `A` | “…equation of order $n$ with constant coefficients” | without “with constant coefficients” | in (3.4.1) and Theorem 3.4.2 the coefficients $p_i(t)$ are variable | medium | open | left as on the slide; noted in [[Lagrange's method]] |
| `⟦M-L14P09⟧` | [[Lec14-en#^s9\|Lec14 p.09]] | `M` | $\alpha_2'(t)=-\dfrac{x_1f(t)}{W[x_1x_2]}$, $\alpha_2=-\int\frac{x_1f}{W}dt+C_2$ | $+\dfrac{x_1f}{W}$ | by Cramer's rule, for $W=x_1x_2'-x_2x_1'$ the sign of $\alpha_2'$ is “+”; $W[x_1,x_2]$ is not defined on the board | medium | resolved | adopted: $\alpha_2'=+\dfrac{x_1f}{W}$ for $W=x_1x_2'-x_2x_1'$ (Def. 3.2.1, Lec12 p.07; confidence raised to high) — [[Example — Lagrange's method for n = 2]] |
| `⟦S-L15P01⟧` | [[Lec15-en#^s1\|Lec15 p.01–02]] | `S` | the date 11.12.2025 and the quote of the day coincide with Lec14 | — | two lectures with the same date (as Lec05/Lec06 in part 1) | high | closed | keep: does not affect the content |
| `⟦A-L15P05⟧` | [[Lec15-en#^s5\|Lec15 p.05]] | `A` | “$x_1,\dots,x_n$ are independent functions” | “unknown functions” | in context they are opposed to the “given functions” | medium | open | left as on the slide; the probable reading “unknown” is given in the note |
| `⟦A-L15P13⟧` | [[Lec15-en#^s13\|Lec15 p.13–14]] | `A` | $x(t)=(x_1,\dots,x_n)^T$, $\det x(t)=W(t)$ | the matrix $(x_1(t)\ \dots\ x_n(t))$ | the matrix is written as a column vector with the same letter | high | resolved | adopted: the matrix $X(t)=(x_1(t)\ \dots\ x_n(t))$ — [[Theorem on properties of solutions of a homogeneous linear system]] |
| `⟦M-L15P14⟧` | [[Lec15-en#^s14\|Lec15 p.14]] | `M` | from $c_1^*x_1(t_0)+\dots+c_n^*x_n(t_0)=0$ directly “$\Rightarrow$ are linearly dependent” | + a reference to uniqueness | a step is skipped: equality at the point $\Rightarrow$ identity on $(a,b)$ | high | resolved | adopted: the missing step (Theorem 4.2.1 + the corollary of Theorem 4.1.1) is added and marked |
| `⟦M-L15P29⟧` | [[Lec15-en#^s29\|Lec15 p.29]] | `M` | “a vector $\gamma\in\mathbb{R}^n$, a number $\lambda\in\mathbb{C}$” | $\gamma\in\mathbb{C}^n$ | slide 32 uses $\bar\gamma$, i.e. $\gamma$ is complex | medium | open | left as on the slide; the note gives $\gamma\in\mathbb{C}^n$ as the probable reading |
| `⟦A-L15P35⟧` | [[Lec15-en#^s35\|Lec15 p.35]] | `A` | $\gamma_m(t)=\sum_{i=0}^{k-1}a_{im}t^i$ (components) vs handwritten $\gamma_2=t\gamma_1$, $\gamma_3=t^2\gamma_1$ | — | one letter for the components and for different vectors; the rank $nk-k$ without proof | medium | open | left as on the slide |
| `⟦S-L16P04⟧` | [[Lec16-en#^s4\|Lec16 p.04–07]] | `S` | the header “Ch. 3. Linear DEs of higher orders”, numbering 4.5.x | “Ch. 4. Linear systems of DEs” | the chapter in the header does not match the numbering and the content (systems) | high | resolved | adopted: §5 belongs to Chapter 4 |
| `⟦T-L16P05⟧` | [[Lec16-en#^s5\|Lec16 p.05]] | `T` | $W(t)=W(t_0)e^{\int_{t_0}^{t_1}\mathrm{Tr}\,\mathbb{P}(\tau)d\tau}$ | the upper limit $t$ | on the board (slide 11) the upper limit is $t$ | high | resolved | adopted: the upper limit $t$ — [[Ostrogradsky–Liouville formula]] |
| `⟦T-L16P09⟧` | [[Lec16-en#^s9\|Lec16 p.09]] | `T` | “the $n$-th row by $(-p_n)$” | $(-p_{1n})$ | to the right of the determinant the factor is $(-p_{1n})$ | high | resolved | adopted: $(-p_{1n})$ — [[Ostrogradsky–Liouville formula]] |

## What part 2 does not include

- The proofs of Theorem 2.6.3 (complete solution and a compact set) and of Lemma 3.3.3 (linear independence of quasi-monomials) are missing from the slides (for 3.3.3 only the idea is given) — see [[Gaps|Gaps]].
- Statements 2–5 of the “Justification of Euler's method” ([[Lec13-en#^s16|Lec13 p.16]]) and the case of multiple eigenvalues for systems ([[Lec15-en#^s35|Lec15 p.35]]) are given without proof.
- When checking the rendering (KaTeX 0.16), 4 formulas in the **part 1** transcriptions turned out not to parse (a double subscript/superscript after the raw extractor output): [[Lec05-en#^s14|Lec05 p.14]] (`g_{n} _{p}`), [[Lec06-en|Lec06]] (`d^{m} ^{-1}`), [[Lec07-en|Lec07]] (`Lip_{x} ,_{lo} _{c}`, 2 places). The part 1 files were not changed; it is recommended to check these places against the PDF.

---

# Stage 2 — check against the renderings and decisions

When writing the `Concepts/` and `Examples/` notes, every formula used from **lectures 1–16** was checked against the page image (PyMuPDF, 800–900 px; doubtful places at 1.6–2.2×). Results:

- 11 new places were found (table below); 8 of them are slips on the boards and slides with an unambiguous fix;
- decisions were made for the part 1 markers (the second table); the original part 1 rows above were not changed;
- **the boards Lec02 p.22–23, Lec03 p.17–20 and Lec07 p.06 render in normal orientation in PyMuPDF** (rotation 0, an ordinary transformation matrix). The part 1 records for these pages were restored “from the meaning” and are wrong in places (for example, the special cases of Theorem 1.3.4 on Lec03 p.20 and the end of the proof of Theorem 1.2.4 on Lec02 p.23); the notes use computations rewritten from the image. The files `Источники/Текст/Lec01–09.md` were not changed.

Formatting rule: an adopted fix is shown in the note next to the marker, and a `[!warning]` callout gives the slide's version.

## New markers of stage 2

| ID | Slide | Type | As written | Alternatives | What is doubtful | Confidence | Status | My decision |
|---|---|---|---|---|---|---|---|---|
| `⟦T-L01P19⟧` | [[Lec01-en#^s19\|Lec01 p.19]] | `T` | “the tangents to the integral curves are perpendicular to the 0y axis” | “to the 0x axis” (parallel to 0y) | at $y=0$ the slope is $k=+\infty$ (p.18), the tangent is vertical | high | resolved | adopted — [[Example — direction field of y′ = x²∕y²]] |
| `⟦T-L02P14⟧` | [[Lec02-en#^s14\|Lec02 p.14]] | `T` | $x_0=\varphi^{-1}(x_0)$ | $\varphi^{-1}(y_0)$ | follows from $\varphi(\varphi^{-1}(y_0))=y_0$ in the same line | high | resolved | adopted — [[Inverse function theorem for equations in symmetric form]] |
| `⟦T-L02P21⟧` | [[Lec02-en#^s21\|Lec02 p.21]] | `T` | condition (3) of the implicit function theorem: $\frac{\partial F}{\partial y}(x_0,y_0)=0$ | $\neq0$ | further down the same board $\frac{\partial F}{\partial y}(x_0,y_0)\neq0$ is checked | high | resolved | adopted — [[Smooth integral theorem]] |
| `⟦T-L02P23⟧` | [[Lec02-en#^s23\|Lec02 p.23]] | `T` | $\frac{\partial u}{\partial x}=-\frac{\partial u}{\partial y}\cdot\frac mn$ | without the minus | from $\frac{\partial u}{\partial x}n=\frac{\partial u}{\partial y}m$; the next line uses “+” | high | resolved | adopted — [[Smooth integral theorem]] |
| `⟦A-L03P06⟧` | [[Lec03-en#^s6\|Lec03 p.06]] | `A` | “the standard form of the general integral for separable equations” | “separated” | the remark is in the proof of Theorem 1.3.1 (separated variables) | medium | open | left as on the board — [[Equation with separated variables]] |
| `⟦M-L03P18⟧` | [[Lec03-en#^s18\|Lec03 p.18–19]] | `M` | in (S): $f(w):=\frac{m w_y-n w_x}{n_x-m_y}$, $\mu=e^{\int f(w)dw}$ | $f(w):=\frac{n_x-m_y}{m w_y-n w_x}$ | the check at the end of the proof needs the reciprocal fraction (it is also obtained in (N) and used in the special cases on p.20) | high | resolved | adopted — [[Theorem on existence of an integrating factor]] |
| `⟦T-L05P12⟧` | [[Lec05-en#^s12\|Lec05 p.12]] | `T` | $\lvert g'(t_m)-f(t,g(t))\rvert<\varepsilon$ | $g'(t)$ | above, $g'(t)=f(t_m,g(t_m))$ for $t\in[t_m,t_{m+1})$ | high | resolved | adopted — [[Lemma on the inequality for Euler polygons]] |
| `⟦T-L05P17⟧` | [[Lec05-en#^s17\|Lec05 p.17]] | `T` | “uniform continuity implies pointwise” | “convergence” | the step derives $g_n(t)\to\varphi(t)$ from $g_n\rightrightarrows\varphi$ | high | resolved | adopted — [[Peano's theorem]] |
| `⟦T-L05P18⟧` | [[Lec05-en#^s18\|Lec05 p.18]] | `T` | $\int_{t_0}^t(g_n'(t)-f(s,g_n(s)))ds$ | $g_n'(s)$ | the variable of integration is $s$ | high | resolved | adopted — [[Peano's theorem]] |
| `⟦T-L06P08⟧` | [[Lec06-en#^s8\|Lec06 p.08]] | `T` | $\frac{dy_m}{dt}=f(t,y_1,\dots,y_{m-1})$ | $f(t,y_1,\dots,y_m)$ | the right-hand side of the equation of order $m$ depends on $y_1,\dots,y_m$ | high | resolved | adopted — [[Reducing an ODE of order m to a normal system]] |
| `⟦S-L07P07⟧` | [[Lec07-en#^s7\|Lec07 p.07]] | `S` | the title “Criterion of (local) Lipschitz continuity for functions” | “a sufficient condition” | Theorem 2.3.1 claims only “$\Rightarrow$” | high | closed | the title is kept; the answers stress “$\Rightarrow$” — [[Criterion of local Lipschitz continuity]] |

## Decisions on the part 1 markers

| ID | Result of the check and decision | Status |
|---|---|---|
| `⟦A-L01P04⟧` | not used in the notes | open |
| `⟦A-L01P05⟧` | the PDE formula did not go into the notes | open |
| `⟦A-L01P13⟧` | the exponents of $\mathbb{R}$ are illegible; [[Example — non-uniqueness for y′ = 2√y]] follows the transcription | open |
| `⟦F-L03P06⟧` | the limits $x_0$, $y_0$ on the board read clearly; the formula is correct | resolved |
| `⟦F-L04P08⟧` | $f(x,\varphi(s))$ is printed **on the slide itself** (a misprint in the source, not only in the text layer); $f(s,\varphi(s))$ adopted, marked in [[Solution of the integral equation]] | resolved |
| `⟦F-L04P11⟧` | the board clearly has $\varphi\in C^1(G)$; written as on the board | resolved |
| `⟦F-L05P09⟧` | checked against the rendering | resolved |
| `⟦F-L05P10⟧` | checked against the rendering | resolved |
| `⟦F-L05P16⟧` | at the end of item 2 the board says “uniform boundedness is proved” (a slip); “equicontinuity” adopted, marked in [[Lemma on uniform boundedness and equicontinuity of Euler polygons]] | resolved |
| `⟦F-L05P17⟧` | checked against the rendering; the slip is moved to `⟦T-L05P17⟧` | resolved |
| `⟦F-L05P18⟧` | checked against the rendering; the slip is moved to `⟦T-L05P18⟧` | resolved |
| `⟦F-L07P08⟧` | checked against the rendering ($L=n\cdot M$; on the boards the dimension is denoted $n$) | resolved |
| `⟦F-L08P02⟧` | a joke formula in the quote of the day; not used in the notes | closed |
| `⟦F-L08P10⟧` | checked against the rendering ($R$ is given by the non-strict inequalities $\le$) | resolved |
| `⟦F-L08P12⟧` | checked against the rendering | resolved |
| `⟦F-L09P10⟧` | checked against the rendering | resolved |
| `⟦F-L09P14⟧` | checked against the rendering | resolved |
| `⟦G-L06P04⟧` | the page is the title page of the chapter “Chapter 2. Systems of differential equations”; there is no gap | resolved |
| `⟦S-L02P07⟧` | the notes use the typeset numbering (1.2.2)/(1.2.3), marked | resolved |
| `⟦S-L03P00⟧` | does not affect the notes | closed |
| `⟦S-L05P08⟧` | $h=\min\{a,\frac bM\}$ adopted, marked in [[Lemma on properties of Euler polygons]] | resolved |
| `⟦U-L02P22⟧` | the page renders in normal orientation; the notes were checked against the image | resolved |
| `⟦U-L02P23⟧` | the same; the part 1 transcription of this board is wrong, [[Smooth integral theorem]] follows the image | resolved |
| `⟦U-L03P17⟧` | the same for pp.17–20; [[Theorem on existence of an integrating factor]] and [[Integrating factor method]] follow the image | resolved |
| `⟦U-L03P18⟧` | see `⟦U-L03P17⟧` | resolved |
| `⟦U-L03P19⟧` | see `⟦U-L03P17⟧` | resolved |
| `⟦U-L03P20⟧` | see `⟦U-L03P17⟧`; in part 1 the fractions of the special cases are written wrongly | resolved |
| `⟦U-L07P06⟧` | the page renders in normal orientation; [[Jacobian matrix]] was checked against the image | resolved |

---

# Stage 4 — repairing formulas in the part 1 transcriptions

While preparing the translations and the GitHub view, the formulas on **38 typeset slides** of lectures 1–9, which part 1 had taken from the garbled text layer (fractions like `dy dx`, `Lip_{x} ,_{lo} _{c}`, broken determinants and systems), were rewritten in correct LaTeX. The correct form comes from the page images checked at stage 2 (the same formulas appear in the `Concepts/` notes). The Russian text of the slides was not changed; the handwritten notes on these slides are added in words (“Handwritten: …”).

- Repaired sections: Lec01 pp. 7–12, 14, 15, 18; Lec02 pp. 6, 8, 20; Lec03 pp. 8, 10, 15; Lec04 p. 7; Lec05 pp. 4, 8, 11, 13, 14; Lec06 pp. 5, 6, 9, 13–16; Lec07 pp. 4, 5, 7; Lec08 pp. 4, 8, 11; Lec09 pp. 4, 5, 8, 11.
- The four formulas that KaTeX previously failed to parse (Lec05 p. 14, Lec06 p. 5, Lec07 pp. 5 and 7) now render.
- On Lec05 p. 8 the slide's notation $h=\min\{a,\frac bm\}$ is restored (in part 1 it had been silently replaced by $\frac bM$); the marker `⟦S-L05P08⟧` and the decision on it do not change.

