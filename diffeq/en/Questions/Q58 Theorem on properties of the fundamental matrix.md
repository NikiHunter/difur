---
type: exam-question
id: Q58
number: 58
original: "Теорема о свойствах фундаментальной матрицы."
topic: "[[Theorem on properties of the fundamental matrix]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec15.pdf#page=15]]", "[[Lec15-en#^s15]]", "[[Lec15.pdf#page=16]]", "[[Lec15-en#^s16]]", "[[Lec15.pdf#page=23]]", "[[Lec15-en#^s23]]", "[[Lec15.pdf#page=26]]", "[[Lec15-en#^s26]]", "[[Lec16.pdf#page=5]]", "[[Lec16-en#^s5]]"]
prereqs: ["[[Fundamental matrix]]", "[[Theorem on properties of the fundamental matrix]]", "[[Theorem on properties of solutions of a homogeneous linear system]]"]
status: draft
confidence: medium
time_to_answer: "3 min"
---
# Q58. The theorem on the properties of a fundamental matrix.

> [!abstract] Answer in 30 seconds
> Theorem 4.2.6: if $\Phi$ is a fundamental matrix of the system $\frac{dx}{dt}=\mathbb{P}(t)x$, then $\frac{d\Phi}{dt}=\mathbb{P}(t)\Phi$; the proof goes column by column: $\frac{d\varphi_i}{dt}=\mathbb{P}\varphi_i$ ([[Lec15.pdf#page=23|L15, sl. 23]]). Moreover, $\det\Phi(t)=W(t)\neq0$ for all $t$ (the corollary of Theorem 4.2.2) ([[Lec15.pdf#page=15|L15, sl. 15]]).

## Detailed answer

### Definitions

![[Fundamental matrix#^def]]

### Theorem

![[Theorem on properties of the fundamental matrix#^thm]]

![[Theorem on properties of solutions of a homogeneous linear system#^cor]]

### Proof

![[Theorem on properties of the fundamental matrix#^proof]]

## Answer outline (what to say, in order)

1. The definition of a fundamental matrix.
2. Theorem 4.2.6: the matrix equation.
3. The proof column by column.
4. Non-degeneracy of $\Phi(t)$.

## What else they may ask

- Used in Lagrange's method for systems ([[Lec15.pdf#page=26|L15, sl. 26]]).
- The Ostrogradsky–Liouville formula for $\det\Phi$ ([[Lec16.pdf#page=5|L16, sl. 5]]).

## Typical mistakes

- The “properties of the fundamental matrix” on the slides are Theorem 4.2.6 on the matrix equation; non-degeneracy comes from the corollary of Theorem 4.2.2 ([[Lec15.pdf#page=23|L15, sl. 23]], [[Lec15.pdf#page=15|sl. 15]]).

## Related questions

- [[Q57 General form of a fundamental matrix]] — The general form of a fundamental matrix.
- [[Q60 Justification of Lagrange's method for linear systems]] — Justification of Lagrange's method for linear systems (the method of variation of an arbitrary constant).
- [[Q63 Ostrogradsky–Liouville formula]] — The Ostrogradsky–Liouville formula.

## Flashcards

#flashcards/ode

Theorem 4.2.6?::$\Phi$ is a fundamental matrix ⇒ $\frac{d\Phi}{dt}=\mathbb{P}(t)\Phi$ ([[Lec15.pdf#page=23|L15, sl. 23]])

## Sources

- [[Lec15.pdf#page=15|L15, sl. 15]] · [[Lec15-en#^s15|transcript Lec15, slide 15]]
- [[Lec15.pdf#page=16|L15, sl. 16]] · [[Lec15-en#^s16|transcript Lec15, slide 16]]
- [[Lec15.pdf#page=23|L15, sl. 23]] · [[Lec15-en#^s23|transcript Lec15, slide 23]]
- [[Lec15.pdf#page=26|L15, sl. 26]] · [[Lec15-en#^s26|transcript Lec15, slide 26]]
- [[Lec16.pdf#page=5|L16, sl. 5]] · [[Lec16-en#^s5|transcript Lec16, slide 5]]

Notes: [[Fundamental matrix]], [[Theorem on properties of the fundamental matrix]], [[Theorem on properties of solutions of a homogeneous linear system]]
