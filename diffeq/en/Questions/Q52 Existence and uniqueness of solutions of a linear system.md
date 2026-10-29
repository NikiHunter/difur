---
type: exam-question
id: Q52
number: 52
original: "Существование и единственность решений линейной системы дифференциальных уравнений."
topic: "[[Existence and uniqueness theorem for linear systems]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec11b.pdf#page=11]]", "[[Lec11b-en#^s11]]", "[[Lec15.pdf#page=5]]", "[[Lec15-en#^s5]]", "[[Lec15.pdf#page=6]]", "[[Lec15-en#^s6]]", "[[Lec15.pdf#page=7]]", "[[Lec15-en#^s7]]", "[[Lec15.pdf#page=14]]", "[[Lec15-en#^s14]]", "[[Lec15.pdf#page=19]]", "[[Lec15-en#^s19]]"]
prereqs: ["[[Linear system of ODEs]]", "[[Existence and uniqueness theorem for linear systems]]"]
status: draft
confidence: low
time_to_answer: "3 min"
---
# Q52. Existence and uniqueness of solutions of a linear system of differential equations.

> [!abstract] Answer in 30 seconds
> A linear system $\frac{dx_i}{dt}=\sum_jp_{ij}(t)x_j+q_i(t)$ with given $p_{ij},q_i\in C[a,b]$ ([[Lec15.pdf#page=5|L15, sl. 5]]), in vector form $\frac{dx}{dt}=\mathbb{P}(t)x+Q(t)$ ([[Lec15.pdf#page=6|L15, sl. 6]]). Theorem 4.1.1: for $\mathbb{P},Q\in C[a,b]$ the Cauchy problem has a solution for any $(t_0,x_0)\in(a,b)\times\mathbb{R}^n$, $G=(a,b)\times\mathbb{R}^n$ is a uniqueness domain, and every complete solution is defined on $(a,b)$; corollary: solutions that coincide at one point coincide on $(a,b)$ ([[Lec15.pdf#page=7|L15, sl. 7]]).

## Detailed answer

### Definitions

![[Linear system of ODEs#^def]]

![[Linear system of ODEs#^def2]]

### Theorem

![[Existence and uniqueness theorem for linear systems#^thm]]

![[Existence and uniqueness theorem for linear systems#^cor]]

A possible derivation from the theorems of Chapter 2 — in the block “Addition beyond the lecture material” of the note [[Existence and uniqueness theorem for linear systems]] ([[Lec15.pdf#page=7|L15, sl. 7]]).

> [!gap] Proof of Theorem 4.1.1
> The slide gives only the statements of the theorem and the corollary ([[Lec15.pdf#page=7|L15, sl. 7]]).

## Answer outline (what to say, in order)

1. A linear system and its vector form.
2. Theorem 4.1.1: three items.
3. The corollary on the coincidence of solutions.
4. Where it is used: Theorems 4.2.2, 4.2.4.

## What else they may ask

- The same reduction for an LDE-$n$ — Theorem 3.1.1 ([[Lec11b.pdf#page=11|L11b, sl. 11]]).
- The corollary is used in Theorems 4.2.2 and 4.2.4 ([[Lec15.pdf#page=14|L15, sl. 14]], [[Lec15.pdf#page=19|sl. 19]]).

## Typical mistakes

- “$x_1,\dots,x_n$ are independent functions” on the slide — the meaning is unknown functions ⟦A-L15P05⟧ ([[Lec15.pdf#page=5|L15, sl. 5]]).
- Item 3 is a feature of linear systems: a complete solution is defined on the whole of $(a,b)$ ([[Lec15.pdf#page=7|L15, sl. 7]]).

## Related questions

- [[Q40 Existence and uniqueness theorem for LDE-n]] — Existence and uniqueness theorem for an LDE-n.
- [[Q53 Theorem on the solution set of a homogeneous linear system]] — The theorem on the set of solutions of a homogeneous linear system.
- [[Q34 Existence and uniqueness theorem]] — Existence and uniqueness theorem.

## Flashcards

#flashcards/ode

Theorem 4.1.1 on a linear system?::$\mathbb{P},Q\in C[a,b]$ ⇒ the Cauchy problem has a solution, $G=(a,b)\times\mathbb{R}^n$ is a uniqueness domain, complete solutions are defined on $(a,b)$ ([[Lec15.pdf#page=7|L15, sl. 7]])

## Sources

- [[Lec11b.pdf#page=11|L11b, sl. 11]] · [[Lec11b-en#^s11|transcript Lec11b, slide 11]]
- [[Lec15.pdf#page=5|L15, sl. 5]] · [[Lec15-en#^s5|transcript Lec15, slide 5]]
- [[Lec15.pdf#page=6|L15, sl. 6]] · [[Lec15-en#^s6|transcript Lec15, slide 6]]
- [[Lec15.pdf#page=7|L15, sl. 7]] · [[Lec15-en#^s7|transcript Lec15, slide 7]]
- [[Lec15.pdf#page=14|L15, sl. 14]] · [[Lec15-en#^s14|transcript Lec15, slide 14]]
- [[Lec15.pdf#page=19|L15, sl. 19]] · [[Lec15-en#^s19|transcript Lec15, slide 19]]

Notes: [[Linear system of ODEs]], [[Existence and uniqueness theorem for linear systems]]
