---
type: exam-question
id: Q54
number: 54
original: "Теорема о свойствах решений линейной однородной системы."
topic: "[[Theorem on properties of solutions of a homogeneous linear system]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec12.pdf#page=8]]", "[[Lec12-en#^s8]]", "[[Lec15.pdf#page=7]]", "[[Lec15-en#^s7]]", "[[Lec15.pdf#page=10]]", "[[Lec15-en#^s10]]", "[[Lec15.pdf#page=11]]", "[[Lec15-en#^s11]]", "[[Lec15.pdf#page=12]]", "[[Lec15-en#^s12]]", "[[Lec15.pdf#page=13]]", "[[Lec15-en#^s13]]", "[[Lec15.pdf#page=14]]", "[[Lec15-en#^s14]]", "[[Lec15.pdf#page=15]]", "[[Lec15-en#^s15]]"]
prereqs: ["[[Linear dependence of vector functions]]", "[[Determinant of solutions of a homogeneous linear system]]", "[[Theorem on properties of solutions of a homogeneous linear system]]"]
status: draft
confidence: high
time_to_answer: "8 min"
---
# Q54. The theorem on the properties of solutions of a homogeneous linear system.

> [!abstract] Answer in 30 seconds
> For solutions $x_1,\dots,x_n$ of a homogeneous system in $\mathbb{R}^n$ $W(t)=\det(x_1(t),\dots,x_n(t))$; Theorem 4.2.2: linear dependence on $(a,b)$, $W\equiv0$ and $W(t_0)=0$ at one point are equivalent ([[Lec15.pdf#page=11|L15, sl. 11]]); the corollary is the same for independence and $W\neq0$ ([[Lec15.pdf#page=15|L15, sl. 15]]). (3)⇒(1): from $W(t_0)=0$ we find $C^*\neq0$ with $\sum c_i^*x_i(t_0)=0$, and a solution vanishing at $t_0$ is identically zero by uniqueness ⟦M-L15P14⟧ ([[Lec15.pdf#page=14|L15, sl. 14]], [[Lec15.pdf#page=7|sl. 7]]).

## Detailed answer

### Definitions

![[Linear dependence of vector functions#^def]]

![[Determinant of solutions of a homogeneous linear system#^def]]

### Theorem

![[Theorem on properties of solutions of a homogeneous linear system#^thm]]

![[Theorem on properties of solutions of a homogeneous linear system#^cor]]

### Proof

![[Theorem on properties of solutions of a homogeneous linear system#^proof]]

## Answer outline (what to say, in order)

1. Definitions 4.2.1 and 4.2.2.
2. The statement of Theorem 4.2.2; the scheme ① ⇒ ② ⇒ ③ ⇒ ①.
3. ① ⇒ ②: $X(t)C=0$ with $C\neq0$ ⇒ $\det X=0$.
4. ③ ⇒ ①: $C^*\neq0$ at the point $t_0$ and uniqueness (the step skipped on the board).
5. The corollary.

## What else they may ask

- Do not confuse the $W$ of a system with the Wronskian $\mathcal W$ of an equation — “Do not confuse!!!” ([[Lec15.pdf#page=12|L15, sl. 12]]).
- The analogue for an HLDE-$n$ is Theorem 3.2.2 ([[Lec12.pdf#page=8|L12, sl. 8]]).

## Typical mistakes

- On the board the matrix $(x_1\ \dots\ x_n)$ is written as a column with the same letter $x(t)$ ⟦A-L15P13⟧ ([[Lec15.pdf#page=13|L15, sl. 13]]).
- The step “equality at a point ⇒ identity” is skipped on the board — in the answer, refer to the corollary of Theorem 4.1.1 ⟦M-L15P14⟧ ([[Lec15.pdf#page=14|L15, sl. 14]]).

## Related questions

- [[Q53 Theorem on the solution set of a homogeneous linear system]] — The theorem on the set of solutions of a homogeneous linear system.
- [[Q55 Existence of a fundamental matrix]] — Existence of a fundamental matrix.
- [[Q43 Theorem on properties of the Wronskian]] — The theorem on the properties of the Wronski determinant.

## Flashcards

#flashcards/ode

Theorem 4.2.2 for solutions of a homogeneous system?::Linearly dependent ⇔ $W\equiv0$ ⇔ $W(t_0)=0$ at one point, $W=\det(x_1,\dots,x_n)$ ([[Lec15.pdf#page=11|L15, sl. 11]])

## Sources

- [[Lec12.pdf#page=8|L12, sl. 8]] · [[Lec12-en#^s8|transcript Lec12, slide 8]]
- [[Lec15.pdf#page=7|L15, sl. 7]] · [[Lec15-en#^s7|transcript Lec15, slide 7]]
- [[Lec15.pdf#page=10|L15, sl. 10]] · [[Lec15-en#^s10|transcript Lec15, slide 10]]
- [[Lec15.pdf#page=11|L15, sl. 11]] · [[Lec15-en#^s11|transcript Lec15, slide 11]]
- [[Lec15.pdf#page=12|L15, sl. 12]] · [[Lec15-en#^s12|transcript Lec15, slide 12]]
- [[Lec15.pdf#page=13|L15, sl. 13]] · [[Lec15-en#^s13|transcript Lec15, slide 13]]
- [[Lec15.pdf#page=14|L15, sl. 14]] · [[Lec15-en#^s14|transcript Lec15, slide 14]]
- [[Lec15.pdf#page=15|L15, sl. 15]] · [[Lec15-en#^s15|transcript Lec15, slide 15]]

Notes: [[Linear dependence of vector functions]], [[Determinant of solutions of a homogeneous linear system]], [[Theorem on properties of solutions of a homogeneous linear system]]
