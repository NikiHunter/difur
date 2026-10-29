---
type: exam-question
id: Q56
number: 56
original: "Общее решение линейной однородной системы."
topic: "[[Theorem on the general solution of a homogeneous linear system]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec13.pdf#page=4]]", "[[Lec13-en#^s4]]", "[[Lec15.pdf#page=8]]", "[[Lec15-en#^s8]]", "[[Lec15.pdf#page=16]]", "[[Lec15-en#^s16]]", "[[Lec15.pdf#page=18]]", "[[Lec15-en#^s18]]", "[[Lec15.pdf#page=19]]", "[[Lec15-en#^s19]]", "[[Lec15.pdf#page=20]]", "[[Lec15-en#^s20]]"]
prereqs: ["[[Fundamental matrix]]", "[[Theorem on the general solution of a homogeneous linear system]]"]
status: draft
confidence: high
time_to_answer: "4 min"
---
# Q56. General solution of a homogeneous linear system.

> [!abstract] Answer in 30 seconds
> Theorem 4.2.4: if $\Phi(t)$ is a fundamental matrix, then for every solution $x(t)$ of the homogeneous system there is a unique $c\in\mathbb{R}^n$ with $x(t)=\Phi(t)c$ ([[Lec15.pdf#page=18|L15, sl. 18]]). Proof: the system $\Phi(t_0)C=x(t_0)$ is uniquely solvable since $\det\Phi(t_0)=W(t_0)\neq0$; $\varphi=\Phi C^*$ is a solution with the same value at $t_0$, so by uniqueness $\varphi\equiv x$ ([[Lec15.pdf#page=19|L15, sl. 19]]).

## Detailed answer

### Definitions

![[Fundamental matrix#^def]]

### Theorem

![[Theorem on the general solution of a homogeneous linear system#^thm]]

### Proof

![[Theorem on the general solution of a homogeneous linear system#^proof]]

## Answer outline (what to say, in order)

1. The statement of Theorem 4.2.4.
2. The algebraic system at $t_0$, $\det\Phi(t_0)\neq0$.
3. $\varphi=\Phi C^*$ is a solution; coincidence at $t_0$.
4. Uniqueness ⇒ $\varphi\equiv x$.

## What else they may ask

- The analogue for an HLDE-$n$ is Theorem 3.2.4 ([[Lec13.pdf#page=4|L13, sl. 4]]).
- The general form of a fundamental matrix — Q57 ([[Lec15.pdf#page=20|L15, sl. 20]]).

## Typical mistakes

- $\Phi c$ is a linear combination of solutions and hence itself a solution (Theorem 4.2.1) ([[Lec15.pdf#page=8|L15, sl. 8]]).

## Related questions

- [[Q55 Existence of a fundamental matrix]] — Existence of a fundamental matrix.
- [[Q57 General form of a fundamental matrix]] — The general form of a fundamental matrix.
- [[Q59 General solution of an inhomogeneous linear system]] — General solution of an inhomogeneous linear system.
- [[Q45 Theorem on the general solution of an HLDE-n]] — The theorem on the general solution of an HLDE-n.

## Flashcards

#flashcards/ode

The general solution of a homogeneous linear system?::$x(t)=\Phi(t)c$, with $c\in\mathbb{R}^n$ unique for each solution ([[Lec15.pdf#page=18|L15, sl. 18]])

## Sources

- [[Lec13.pdf#page=4|L13, sl. 4]] · [[Lec13-en#^s4|transcript Lec13, slide 4]]
- [[Lec15.pdf#page=8|L15, sl. 8]] · [[Lec15-en#^s8|transcript Lec15, slide 8]]
- [[Lec15.pdf#page=16|L15, sl. 16]] · [[Lec15-en#^s16|transcript Lec15, slide 16]]
- [[Lec15.pdf#page=18|L15, sl. 18]] · [[Lec15-en#^s18|transcript Lec15, slide 18]]
- [[Lec15.pdf#page=19|L15, sl. 19]] · [[Lec15-en#^s19|transcript Lec15, slide 19]]
- [[Lec15.pdf#page=20|L15, sl. 20]] · [[Lec15-en#^s20|transcript Lec15, slide 20]]

Notes: [[Fundamental matrix]], [[Theorem on the general solution of a homogeneous linear system]]
