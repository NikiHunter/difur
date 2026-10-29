---
type: exam-question
id: Q45
number: 45
original: "Теорема об общем решении ОДЛУ-n."
topic: "[[Theorem on the general solution of an HLDE-n]]"
tags: [exam, ode/linear-homogeneous]
sources: ["[[Lec13.pdf#page=4]]", "[[Lec13-en#^s4]]", "[[Lec13.pdf#page=5]]", "[[Lec13-en#^s5]]", "[[Lec13.pdf#page=6]]", "[[Lec13-en#^s6]]", "[[Lec13.pdf#page=7]]", "[[Lec13-en#^s7]]", "[[Lec13.pdf#page=16]]", "[[Lec13-en#^s16]]", "[[Lec15.pdf#page=18]]", "[[Lec15-en#^s18]]"]
prereqs: ["[[Theorem on the general solution of an HLDE-n]]"]
status: draft
confidence: high
time_to_answer: "7 min"
---
# Q45. The theorem on the general solution of an HLDE-n.

> [!abstract] Answer in 30 seconds
> Theorem 3.2.4: if $\varphi_1,\dots,\varphi_n$ is an FSS of an HLDE-$n$, then every solution can be written uniquely as $x=c_1\varphi_1+\dots+c_n\varphi_n$; Corollary 3.2.3: an FSS is a basis of the solution space, and to find all solutions it is enough to find an FSS ([[Lec13.pdf#page=4|L13, sl. 4]]). Existence of the coefficients — from the algebraic system at the point $t_0$ with a nonzero Wronskian and the uniqueness theorem ([[Lec13.pdf#page=5|L13, sl. 5]], [[Lec13.pdf#page=6|sl. 6]]); uniqueness — from the linear independence of the FSS ([[Lec13.pdf#page=7|L13, sl. 7]]).

## Detailed answer

### Theorem

![[Theorem on the general solution of an HLDE-n#^thm]]

![[Theorem on the general solution of an HLDE-n#^cor]]

### Proof

![[Theorem on the general solution of an HLDE-n#^proof]]

## Answer outline (what to say, in order)

1. The statement of Theorem 3.2.4.
2. The system for $c_i$ at the point $t_0$; its determinant is the Wronskian of the FSS ($\neq0$).
3. The function $\tilde x=\sum\tilde c_i\varphi_i$ and the uniqueness theorem.
4. Uniqueness of the expansion via independence.
5. Corollary: a basis; the conclusion about an FSS.

## What else they may ask

- How to find an FSS for constant coefficients — Euler's method, Q49 ([[Lec13.pdf#page=16|L13, sl. 16]]).
- The analogue for systems is Theorem 4.2.4 ([[Lec15.pdf#page=18|L15, sl. 18]]).

## Typical mistakes

- The determinant of the system at $t_0$ is the Wronskian of the FSS; it is $\neq0$ by Corollary 3.2.2 ([[Lec13.pdf#page=5|L13, sl. 5]]).
- Both existence and uniqueness of the expansion must be proved ([[Lec13.pdf#page=6|L13, sl. 6]]).

## Related questions

- [[Q44 Fundamental system of solutions and the theorem on its existence]] — Fundamental system of solutions. The theorem on the existence of an FSS.
- [[Q50 General solution of an ILDE-n]] — General solution of an inhomogeneous linear differential equation of order n.
- [[Q56 General solution of a homogeneous linear system]] — General solution of a homogeneous linear system.

## Flashcards

#flashcards/ode

Theorem 3.2.4 on the general solution of an HLDE-$n$?::Every solution is $x=c_1\varphi_1+\dots+c_n\varphi_n$ with a unique set $c_i$, where $\varphi_i$ is an FSS ([[Lec13.pdf#page=4|L13, sl. 4]])

## Sources

- [[Lec13.pdf#page=4|L13, sl. 4]] · [[Lec13-en#^s4|transcript Lec13, slide 4]]
- [[Lec13.pdf#page=5|L13, sl. 5]] · [[Lec13-en#^s5|transcript Lec13, slide 5]]
- [[Lec13.pdf#page=6|L13, sl. 6]] · [[Lec13-en#^s6|transcript Lec13, slide 6]]
- [[Lec13.pdf#page=7|L13, sl. 7]] · [[Lec13-en#^s7|transcript Lec13, slide 7]]
- [[Lec13.pdf#page=16|L13, sl. 16]] · [[Lec13-en#^s16|transcript Lec13, slide 16]]
- [[Lec15.pdf#page=18|L15, sl. 18]] · [[Lec15-en#^s18|transcript Lec15, slide 18]]

Notes: [[Theorem on the general solution of an HLDE-n]]
