---
type: exam-question
id: Q44
number: 44
original: "Фундаментальная система решений. Теорема о существовании ФСР."
topic: "[[Fundamental system of solutions]]"
tags: [exam, ode/linear-homogeneous]
sources: ["[[Lec11b.pdf#page=8]]", "[[Lec11b-en#^s8]]", "[[Lec12.pdf#page=8]]", "[[Lec12-en#^s8]]", "[[Lec12.pdf#page=13]]", "[[Lec12-en#^s13]]", "[[Lec12.pdf#page=14]]", "[[Lec12-en#^s14]]", "[[Lec13.pdf#page=4]]", "[[Lec13-en#^s4]]"]
prereqs: ["[[Fundamental system of solutions]]", "[[Theorem on existence of a fundamental system]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q44. Fundamental system of solutions. The theorem on the existence of an FSS.

> [!abstract] Answer in 30 seconds
> An FSS is a set of $n$ linearly independent solutions of an HLDE-$n$ ([[Lec12.pdf#page=13|L12, sl. 13]]). Theorem 3.2.3: every HLDE-$n$ has an FSS; proof: the solutions $\varphi_k$ of the Cauchy problems at the point $t_0$ whose initial data are the $k$-th unit column; their Wronskian is $\mathcal W(t_0)=\det E=1\neq0$, so they are linearly independent ([[Lec12.pdf#page=14|L12, sl. 14]]).

## Detailed answer

### Definitions

![[Fundamental system of solutions#^def]]

### Theorem

![[Theorem on existence of a fundamental system#^thm]]

### Proof

![[Theorem on existence of a fundamental system#^proof]]

## Answer outline (what to say, in order)

1. Definition 3.2.2.
2. Theorem 3.2.3.
3. $n$ Cauchy problems with unit columns as initial data (existence — Theorem 3.1.1).
4. $\mathcal W(t_0)=1\neq0$ ⇒ independence (Corollary 3.2.2).

## What else they may ask

- Why $\mathcal W(t_0)\neq0$ is enough — Corollary 3.2.2 ([[Lec12.pdf#page=8|L12, sl. 8]]).
- An FSS is a basis of the solution space, Q45 ([[Lec13.pdf#page=4|L13, sl. 4]]).
- Existence of solutions of the Cauchy problems — Theorem 3.1.1 ([[Lec11b.pdf#page=8|L11b, sl. 8]]).

## Typical mistakes

- An FSS consists of exactly $n$ solutions; $n$ is the order of the equation ([[Lec12.pdf#page=13|L12, sl. 13]]).

## Related questions

- [[Q43 Theorem on properties of the Wronskian]] — The theorem on the properties of the Wronski determinant.
- [[Q45 Theorem on the general solution of an HLDE-n]] — The theorem on the general solution of an HLDE-n.
- [[Q55 Existence of a fundamental matrix]] — Existence of a fundamental matrix.

## Flashcards

#flashcards/ode

What is an FSS?::A set of $n$ linearly independent solutions of an HLDE-$n$ ([[Lec12.pdf#page=13|L12, sl. 13]])
How is the FSS constructed in Theorem 3.2.3?::Solutions of the Cauchy problems at $t_0$ with initial data $e_1,\dots,e_n$; $\mathcal W(t_0)=\det E=1$ ([[Lec12.pdf#page=14|L12, sl. 14]])

## Sources

- [[Lec11b.pdf#page=8|L11b, sl. 8]] · [[Lec11b-en#^s8|transcript Lec11b, slide 8]]
- [[Lec12.pdf#page=8|L12, sl. 8]] · [[Lec12-en#^s8|transcript Lec12, slide 8]]
- [[Lec12.pdf#page=13|L12, sl. 13]] · [[Lec12-en#^s13|transcript Lec12, slide 13]]
- [[Lec12.pdf#page=14|L12, sl. 14]] · [[Lec12-en#^s14|transcript Lec12, slide 14]]
- [[Lec13.pdf#page=4|L13, sl. 4]] · [[Lec13-en#^s4|transcript Lec13, slide 4]]

Notes: [[Fundamental system of solutions]], [[Theorem on existence of a fundamental system]]
