---
type: exam-question
id: Q55
number: 55
original: "Существование фундаментальной матрицы."
topic: "[[Theorem on existence of a fundamental matrix]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec12.pdf#page=14]]", "[[Lec12-en#^s14]]", "[[Lec15.pdf#page=7]]", "[[Lec15-en#^s7]]", "[[Lec15.pdf#page=15]]", "[[Lec15-en#^s15]]", "[[Lec15.pdf#page=16]]", "[[Lec15-en#^s16]]", "[[Lec15.pdf#page=17]]", "[[Lec15-en#^s17]]"]
prereqs: ["[[Fundamental matrix]]", "[[Theorem on existence of a fundamental matrix]]"]
status: draft
confidence: high
time_to_answer: "4 min"
---
# Q55. Existence of a fundamental matrix.

> [!abstract] Answer in 30 seconds
> A fundamental matrix is the $\Phi(t)=(x_1(t)\ \dots\ x_n(t))$ of $n$ linearly independent solutions of a homogeneous system ([[Lec15.pdf#page=16|L15, sl. 16]]). Theorem 4.2.3: it exists — take the solutions $x_i$ of the Cauchy problems with $x_i(t_0)=e_i$; $\det\Phi(t_0)=\det E=1\neq0$, so the solutions are independent ([[Lec15.pdf#page=16|L15, sl. 16]], [[Lec15.pdf#page=17|sl. 17]]).

## Detailed answer

### Definitions

![[Fundamental matrix#^def]]

### Theorem

![[Theorem on existence of a fundamental matrix#^thm]]

### Proof

![[Theorem on existence of a fundamental matrix#^proof]]

## Answer outline (what to say, in order)

1. Definition 4.2.3.
2. Theorem 4.2.3.
3. Cauchy problems with initial data $(t_0,e_i)$.
4. $W(t_0)=\det E=1$ ⇒ independence (the corollary of Theorem 4.2.2).

## What else they may ask

- Why $W(t_0)\neq0$ is enough — the corollary of Theorem 4.2.2 ([[Lec15.pdf#page=15|L15, sl. 15]]).
- The analogue for an HLDE-$n$ is Theorem 3.2.3 ([[Lec12.pdf#page=14|L12, sl. 14]]).

## Typical mistakes

- Existence of solutions of the Cauchy problems with initial data $(t_0,e_i)$ — by Theorem 4.1.1 ([[Lec15.pdf#page=7|L15, sl. 7]], [[Lec15.pdf#page=17|sl. 17]]).

## Related questions

- [[Q54 Theorem on properties of solutions of a homogeneous linear system]] — The theorem on the properties of solutions of a homogeneous linear system.
- [[Q56 General solution of a homogeneous linear system]] — General solution of a homogeneous linear system.
- [[Q44 Fundamental system of solutions and the theorem on its existence]] — Fundamental system of solutions. The theorem on the existence of an FSS.

## Flashcards

#flashcards/ode

How is the fundamental matrix constructed in Theorem 4.2.3?::Solutions $x_i$ with $x_i(t_0)=e_i$; $\det\Phi(t_0)=\det E=1\neq0$ ([[Lec15.pdf#page=17|L15, sl. 17]])

## Sources

- [[Lec12.pdf#page=14|L12, sl. 14]] · [[Lec12-en#^s14|transcript Lec12, slide 14]]
- [[Lec15.pdf#page=7|L15, sl. 7]] · [[Lec15-en#^s7|transcript Lec15, slide 7]]
- [[Lec15.pdf#page=15|L15, sl. 15]] · [[Lec15-en#^s15|transcript Lec15, slide 15]]
- [[Lec15.pdf#page=16|L15, sl. 16]] · [[Lec15-en#^s16|transcript Lec15, slide 16]]
- [[Lec15.pdf#page=17|L15, sl. 17]] · [[Lec15-en#^s17|transcript Lec15, slide 17]]

Notes: [[Fundamental matrix]], [[Theorem on existence of a fundamental matrix]]
