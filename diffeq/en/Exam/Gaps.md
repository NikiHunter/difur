---
type: gaps
part: [1, 2]
status: open
---
# Gaps in the evidence base

This page records what is **not in the processed sources**. Presenting missing material as the content of the lectures is forbidden.

> [!gap] The list of exam questions is missing
> The authoritative list of questions is in the file `Вопросы к экзамену.docx` **in the second part of the archive**. As instructed by the user, the second archive and this file were not read in the current pass. No question has been formulated or answered. See [[Issues register]].

> [!gap] Lectures 10–16 are not processed
> The eight PDFs of the second part (`ode25_26_lecture_10_notes.pdf` … `ode25_26_lecture_16_notes.pdf`, lecture 11 in two files) are listed in [[Source manifest|MANIFEST]] but were not extracted or read. Any claims about their content are currently inadmissible.

> [!gap] Written exam answers are not written
> Stage 3 (the `Questions/` notes with embedded `![[…#^…]]` blocks) has not started: there is neither a list of questions nor stage 2 (the atomic `Concepts/` and `Examples/` notes). The exam format is **written** (confirmed by the user).

> [!gap] ⟦G-L06P04⟧ One page without text
> Page 4 of the file `Lec06.pdf` contains no extractable text. Its content is available only in the embedded PDF; the transcription is empty. See [[Lec06-en#^s4|Lec06, slide 4]].

> [!warning] Standard facts from outside the course
> If preparing the answers requires a fact that is not on any slide, it must be formatted as `> [!external]` (marked `needs-check`) and must not be attributed to the lectures. The current part has no such insertions.

---

# Update after importing part 2 and stage 2

> [!note] Status of the items above
> The items “The list of exam questions is missing”, “Lectures 10–16 are not processed” and “Written answers are not written” describe the state after part 1 and are **closed**: the questions have been read (63 items, see [[Source manifest|MANIFEST]]), lectures 10–16 are transcribed, stage 2 is done. The item `⟦G-L06P04⟧` is closed: the page is the title page of Chapter 2 (see [[Issues register]]).

## Gaps in the evidence base of the slides (stage 2)

Below are the places where the slides have **no proof or no step of the argument**. In the notes they are formatted as `[!gap]` callouts; the answers to the questions do not make up what is missing. The list is collected automatically from the `Concepts/` and `Examples/` notes.

| Note | Gap | Details |
|---|---|---|
| [[Arzelà–Ascoli lemma]] | The proof of the Arzelà–Ascoli lemma is not given on the slides | The lemma is used as a ready-made fact in the proof of [[Peano's theorem\|Peano's theorem]]. |
| [[Lemma on differentiating a determinant]] | The last step is not written out | The board does not say explicitly that the $k$-th group of terms in the parentheses is the expansion of the determinant with the $k$-th row differentiated. |
| [[Lemma on linear independence of quasi-monomials]] | The proof of Lemma 3.3.3 is not given on the slides | Only the idea is given (induction on the number of distinct $\lambda$); neither the base nor the induction step is worked out. |
| [[Lemma on equivalent integral equations for systems]] | The proof of Lemma 2.4.1 is not given on the slides | For a scalar equation the same statement is proved in [[Lemma on the equivalent integral equation\|Lemma 1.4.1]]; for systems the slides have no separate proof. |
| [[First-order linear equation]] | The formula for the solution of the Cauchy problem is not derived on the slides | Only the general-solution formula is derived on the boards; the formula for the Cauchy problem is given without a derivation. |
| [[Lagrange's method]] | The solvability of the system for $\alpha_i'$ is not discussed on the slides | The slides do not say why the system of Theorem 3.4.2 is solvable. |
| [[Euler's method for linear systems]] | What is not proved in Euler's method for systems | - Case 1: the linear independence of the columns $\gamma_ie^{\lambda_it}$ (i.e. that $\Phi(t)$ is a fundamental matrix) is not proved. - Case 2: that $\psi_1,\psi_2$ are solutions and that $\Psi$ is a fundamental matrix follows from board 34 and [[Theorem on the general form of a fundamental matrix\|Theorem 4.2.5]], but the slides do not make this reference. - Case 3: the claim “rank $=nk-k$” is given without proof. |
| [[Euler's method]] | Items 2–5 on the slide are given without proofs | On slide 16 the statements are listed without derivation; the slides make no explicit “item — lemma” connection. Item 5 (multiple complex roots) is not treated separately. |
| [[General integral]] | The proof of Theorem 1.2.5 is not given on the slides | Slide 24 is the last one of lecture 2; there is no proof. |
| [[Peano's theorem]] | What the slides do not prove | - The solution is constructed only on $[t_0,t_0+h]$ (“We prove that a solution of the integral equation exists on $[t_0,t_0+h]$”, [[Lec05.pdf#page=6\|L5, sl. 6]]); the slides do not treat the segment $[t_0-h,t_0]$ or the passage to an interval containing $t_0$. - Why each of the three terms tends to zero is only indicated on the board by arrows “$\to0$”. |
| [[Picard's theorem]] | What the slides do not prove | The solution is constructed only on $[t_0,t_0+h]$ (“More precisely, we will work with $[t_0,t_0+h]$”, [[Lec08.pdf#page=6\|L8, sl. 6]]); the segment $[t_0-h,t_0]$ is not treated. |
| [[Uniqueness theorem for first-order ODEs]] | The proof is not given in lecture 1 | Theorem 1.1.2 is given only as a statement. The slides prove uniqueness only for normal systems in Chapter 2 — see [[Uniqueness theorem]]; the slides do not derive Theorem 1.1.2 from it explicitly. |
| [[Theorem on the linearity of the operator L]] | The slides do not give a proof of Theorem 3.2.1 | The handwritten insertion only spells out what “linear operator” means. |
| [[Theorem on a complete solution and a compact set]] | The proof of Theorem 2.6.3 is missing from the slides | Slide 7 is the last one in the file [[Lec11a-en]]; there is no proof either on the typeset slides or on the boards. |
| [[Theorem on existence of a complete solution]] | What the slides leave unjustified | The step “extend this solution to the right and to the left as long as possible” is given without a proof that this process leads to a solution on a maximal interval. The conditions on $f$ (probably the same as in §6: $f\in C(G)$, $f\in\mathrm{Lip}_{x,loc}(G)$, [[Lec10.pdf#page=9\|L10, sl. 9]]) are not repeated in the statement of Theorem 2.6.2. |
| [[Existence and uniqueness theorem for LDE-n]] | Existence on the whole of $(a,b)$ is not proved on the slides | Item 1 of the theorem claims that a solution exists on the whole of $(a,b)$, while the proof refers to Picard's theorem, which gives a solution only on the interval $[t_0-h,t_0+h]$ ([[Lec08.pdf#page=6\|L8, sl. 6]]). The passage to the whole interval $(a,b)$ is not justified on the slides. |
| [[Existence and uniqueness theorem for linear systems]] | The slides do not give a proof of Theorem 4.1.1 and its corollary | Only the statements are given. |
| [[Existence and uniqueness theorem]] | The slides do not give a proof of Theorem 2.5.2 | Only the statement is given. |
| [[Ostrogradsky–Liouville formula]] | Division by $W$ | The step $\dfrac{dW}{W}=\mathrm{Sp}\,\mathbb{P}\,dt$ assumes $W\neq0$; the case $W\equiv0$ is mentioned separately only in the remark. ([[Lec16.pdf#page=10\|L16, sl. 10]]) |
| [[Characteristic polynomial]] | There is no separate proof of Lemma 3.3.1 | Above the lemma the slide only writes out the identity $L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)$. |

Total gaps of stage 2: **20**.

## Gaps in the exam questions (stage 3)

In the `Questions/` answers these places are formatted as `[!gap]` callouts right in the “Detailed answer” section; the missing proofs were not made up. The confidence of an answer (`confidence` in the properties) is lowered where the gap affects the core of the question.

| Question | Gap | What exactly is missing |
|---|---|---|
| [[Q07 Integral and smooth integral\|Q07]] | The proof of Theorem 1.2.5 is missing from the slides | Only the statement is given ([[Lec02.pdf#page=24\|L2, sl. 24]]). |
| [[Q12 First-order linear equation\|Q12]] | The formula for the Cauchy problem without a derivation | Only the general-solution formula is derived on the boards; the formula for the Cauchy problem is given without a derivation ([[Lec04.pdf#page=4\|L4, sl. 4]]). |
| [[Q14 Beginning of the proof of Peano's theorem\|Q14]] | Only the segment $[t_0,t_0+h]$ | The solution is constructed on $[t_0,t_0+h]$ (“We prove that a solution of the integral equation exists on $[t_0,t_0+h]$”); the slides do not treat the segment $[t_0-h,t_0]$ ([[Lec05.pdf#page=6\|L5, sl. 6]]). |
| [[Q17 Uniform boundedness, equicontinuity, Arzelà–Ascoli lemma\|Q17]] | Proof of the Arzelà–Ascoli lemma | The slides give the lemma without a proof ([[Lec05.pdf#page=14\|L5, sl. 14]]). |
| [[Q19 Completion of the proof of Peano's theorem\|Q19]] | Justifying the three limits | On the board the fact that each of the three terms tends to zero is only indicated by arrows “→0” ([[Lec05.pdf#page=18\|L5, sl. 18]]). |
| [[Q19 Completion of the proof of Peano's theorem\|Q19]] | The segment $[t_0-h,t_0]$ | Existence is proved on $[t_0,t_0+h]$; the other half and the passage to an interval containing $t_0$ are not treated ([[Lec05.pdf#page=6\|L5, sl. 6]]). |
| [[Q20 Normal systems and their relation to ODEs of order m\|Q20]] | The converse direction in Proposition 2.1.1 | The board has “⇔”, but only the fact that a solution of the equation gives a solution of the system is written out ([[Lec06.pdf#page=8\|L6, sl. 8]]). |
| [[Q26 Picard's theorem and the beginning of its proof\|Q26]] | Proof of Lemma 2.4.1 | For systems the lemma is given without a proof (for a scalar equation it is Lemma 1.4.1) ([[Lec08.pdf#page=5\|L8, sl. 5]]). |
| [[Q26 Picard's theorem and the beginning of its proof\|Q26]] | The segment $[t_0-h,t_0]$ | “More precisely, we will work with $[t_0,t_0+h]$” — the second half of the interval is not treated ([[Lec08.pdf#page=6\|L8, sl. 6]]). |
| [[Q30 Completion of the proof of Picard's theorem\|Q30]] | The segment $[t_0-h,t_0]$ | The solution is constructed on $[t_0,t_0+h]$ ([[Lec08.pdf#page=6\|L8, sl. 6]]). |
| [[Q32 Gronwall's lemma\|Q32]] | The case $t\le t_0$ | On the board: “The case $t\le t_0$ is treated similarly” ([[Lec09.pdf#page=14\|L9, sl. 14]]). |
| [[Q33 Uniqueness theorem\|Q33]] | The graphs of the solutions in the neighbourhood $U$ | The board assumes that $(t,\varphi_i(t))\in U(t_0,x_0)$ on the whole of $(a_i,b_i)$; how to shrink the intervals if necessary is not discussed ([[Lec10.pdf#page=5\|L10, sl. 5]]). |
| [[Q34 Existence and uniqueness theorem\|Q34]] | Proof of Theorem 2.5.2 | The slide gives only the statement ([[Lec10.pdf#page=8\|L10, sl. 8]]). |
| [[Q36 Conditions for extending a solution beyond a point\|Q36]] | The interval for $\varphi_1$ in the gluing | On the board the interval of the solution $\varphi_1$ and the domain of continuity of $f$ are written inaccurately ⟦A-L10P12⟧; the passage to the limit as $t\to b$ is given without explanation ([[Lec10.pdf#page=12\|L10, sl. 12]], [[Lec10.pdf#page=13\|sl. 13]]). |
| [[Q37 Theorem on existence of a complete solution\|Q37]] | The extension process | The step “extend this solution to the right and to the left as long as possible” is not justified; the conditions on $f$ are not repeated in the statement ([[Lec11a.pdf#page=5\|L11a, sl. 5]]). |
| [[Q38 Theorem on a complete solution and a compact set\|Q38]] | Proof of Theorem 2.6.3 | The slides have no proof ([[Lec11a.pdf#page=7\|L11a, sl. 7]]). |
| [[Q40 Existence and uniqueness theorem for LDE-n\|Q40]] | Existence on the whole of $(a,b)$ | The proof refers to Picard's theorem, which gives a solution only on $[t_0-h,t_0+h]$; the passage to the whole of $(a,b)$ is not justified on the slides ([[Lec11b.pdf#page=11\|L11b, sl. 11]], [[Lec08.pdf#page=6\|L8, sl. 6]]). |
| [[Q41 Properties of the operator L\|Q41]] | Proof of Theorem 3.2.1 | The handwritten insertion only spells out what “linear operator” means; there is no proof ([[Lec12.pdf#page=5\|L12, sl. 5]]). |
| [[Q46 Characteristic polynomial and its roots\|Q46]] | Proof of Lemma 3.3.1 | Above the lemma only the identity $L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)$ is written out ([[Lec13.pdf#page=8\|L13, sl. 8]]). |
| [[Q47 Quasi-monomials and their linear independence\|Q47]] | Proof of Lemma 3.3.3 | Only the idea is given — induction on the number $S$ of distinct $\lambda$ in the set ([[Lec13.pdf#page=11\|L13, sl. 11]]). |
| [[Q49 Justification of Euler's method\|Q49]] | Items 2–5 without proofs | On the slide “Justification of Euler's method” the statements are listed without derivation; the “item — lemma” correspondence is not indicated, and item 5 (multiple complex roots) is not treated separately ([[Lec13.pdf#page=16\|L13, sl. 16]]). |
| [[Q51 Justification of Lagrange's method\|Q51]] | Solvability of the system for $\alpha_i'$ | The slides do not discuss why the system of Theorem 3.4.2 is solvable ([[Lec14.pdf#page=7\|L14, sl. 7]]). |
| [[Q52 Existence and uniqueness of solutions of a linear system\|Q52]] | Proof of Theorem 4.1.1 | The slide gives only the statements of the theorem and the corollary ([[Lec15.pdf#page=7\|L15, sl. 7]]). |
| [[Q61 Justification of Euler's method for linear systems\|Q61]] | Cases 1 and 3 without proofs | The linear independence of $\gamma_ie^{\lambda_it}$ (case 1) and the claim about the rank $nk-k$ (case 3) are not proved on the slides ([[Lec15.pdf#page=31\|L15, sl. 31]], [[Lec15.pdf#page=35\|sl. 35]]). |
| [[Q62 Lemma on differentiating a determinant\|Q62]] | The last step | The board does not say explicitly that the groups of terms are the expansions of determinants with a differentiated row ([[Lec16.pdf#page=7\|L16, sl. 7]]). |
| [[Q63 Ostrogradsky–Liouville formula\|Q63]] | Division by $W$ | The step $\frac{dW}{W}=\mathrm{Sp}\,\mathbb{P}\,dt$ assumes $W\neq0$; the case $W\equiv0$ is mentioned only in the remark ([[Lec16.pdf#page=10\|L16, sl. 10]], [[Lec16.pdf#page=11\|sl. 11]]). |

Total: **26** gaps in **24** questions.

### Confidence of the answers

| `confidence` | Questions |
|---|---|
| `high` (43) | [[Q01 First-order ODE, solution, integral curve, Cauchy problem\|Q01]], [[Q02 Existence and uniqueness theorems, singular, general and particular solutions\|Q02]], [[Q03 Direction field\|Q03]], [[Q04 Direction field elements and integral curves, method of isoclines\|Q04]], [[Q05 Equation in symmetric form, Cauchy problem, singular point\|Q05]], [[Q06 Existence and uniqueness for equations in symmetric form\|Q06]], [[Q07 Integral and smooth integral\|Q07]], [[Q08 Equations with separated variables\|Q08]], [[Q09 Separable equations\|Q09]], [[Q10 Exact equations\|Q10]], [[Q11 Integrating factor\|Q11]], [[Q12 First-order linear equation\|Q12]], [[Q13 Peano's theorem and the lemma on the equivalent integral equation\|Q13]], [[Q15 Euler polygons and the lemma on their properties\|Q15]], [[Q16 Lemma on the inequality for Euler polygons\|Q16]], [[Q18 Uniform boundedness and equicontinuity of Euler polygons\|Q18]], [[Q20 Normal systems and their relation to ODEs of order m\|Q20]], [[Q21 Mechanical interpretation of a normal system\|Q21]], [[Q22 Vector form of a normal system, norms, vector functions\|Q22]], [[Q23 Lipschitz condition and local Lipschitz condition\|Q23]], [[Q24 Criterion of local Lipschitz continuity\|Q24]], [[Q25 Theorem on Lipschitz functions on compact sets\|Q25]], [[Q27 Lemma on properties of Picard iterates\|Q27]], [[Q28 Lemma on the estimate of Picard iterates\|Q28]], [[Q29 Lemma on uniform convergence of Picard iterates\|Q29]], [[Q31 Uniqueness point and uniqueness domain\|Q31]], [[Q32 Gronwall's lemma\|Q32]], [[Q35 Extension of solutions\|Q35]], [[Q39 Higher-order linear ODEs, basic definitions\|Q39]], [[Q42 Wronskian\|Q42]], [[Q43 Theorem on properties of the Wronskian\|Q43]], [[Q44 Fundamental system of solutions and the theorem on its existence\|Q44]], [[Q45 Theorem on the general solution of an HLDE-n\|Q45]], [[Q48 Real fundamental system\|Q48]], [[Q50 General solution of an ILDE-n\|Q50]], [[Q51 Justification of Lagrange's method\|Q51]], [[Q53 Theorem on the solution set of a homogeneous linear system\|Q53]], [[Q54 Theorem on properties of solutions of a homogeneous linear system\|Q54]], [[Q55 Existence of a fundamental matrix\|Q55]], [[Q56 General solution of a homogeneous linear system\|Q56]], [[Q57 General form of a fundamental matrix\|Q57]], [[Q59 General solution of an inhomogeneous linear system\|Q59]], [[Q60 Justification of Lagrange's method for linear systems\|Q60]] |
| `medium` (14) | [[Q14 Beginning of the proof of Peano's theorem\|Q14]], [[Q17 Uniform boundedness, equicontinuity, Arzelà–Ascoli lemma\|Q17]], [[Q19 Completion of the proof of Peano's theorem\|Q19]], [[Q26 Picard's theorem and the beginning of its proof\|Q26]], [[Q30 Completion of the proof of Picard's theorem\|Q30]], [[Q33 Uniqueness theorem\|Q33]], [[Q36 Conditions for extending a solution beyond a point\|Q36]], [[Q37 Theorem on existence of a complete solution\|Q37]], [[Q40 Existence and uniqueness theorem for LDE-n\|Q40]], [[Q41 Properties of the operator L\|Q41]], [[Q46 Characteristic polynomial and its roots\|Q46]], [[Q58 Theorem on properties of the fundamental matrix\|Q58]], [[Q62 Lemma on differentiating a determinant\|Q62]], [[Q63 Ostrogradsky–Liouville formula\|Q63]] |
| `low` (6) | [[Q34 Existence and uniqueness theorem\|Q34]], [[Q38 Theorem on a complete solution and a compact set\|Q38]], [[Q47 Quasi-monomials and their linear independence\|Q47]], [[Q49 Justification of Euler's method\|Q49]], [[Q52 Existence and uniqueness of solutions of a linear system\|Q52]], [[Q61 Justification of Euler's method for linear systems\|Q61]] |
