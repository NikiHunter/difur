---
type: exam-question
id: Q57
number: 57
original: "Общий вид фундаментальной матрицы."
topic: "[[Theorem on the general form of a fundamental matrix]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec15.pdf#page=20]]", "[[Lec15-en#^s20]]", "[[Lec15.pdf#page=21]]", "[[Lec15-en#^s21]]", "[[Lec15.pdf#page=22]]", "[[Lec15-en#^s22]]", "[[Lec15.pdf#page=34]]", "[[Lec15-en#^s34]]"]
prereqs: ["[[Theorem on the general form of a fundamental matrix]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q57. The general form of a fundamental matrix.

> [!abstract] Answer in 30 seconds
> Theorem 4.2.5: all fundamental matrices are $\Phi(t)\mathbb{A}$, where $\mathbb{A}$ is a constant $n\times n$ matrix with $\det\mathbb{A}\neq0$ ([[Lec15.pdf#page=20|L15, sl. 20]]). ①: by Theorem 4.2.4 the columns of another fundamental matrix $\Phi_1$ equal $\Phi c_i$, i.e. $\Phi_1=\Phi\tilde C$ and $\det\tilde C\neq0$ ([[Lec15.pdf#page=21|L15, sl. 21]]); ②: the columns of $\Phi\mathbb{A}$ are linear combinations of solutions, and $\det(\Phi\mathbb{A})=\det\Phi\det\mathbb{A}\neq0$ ([[Lec15.pdf#page=22|L15, sl. 22]]).

## Detailed answer

### Theorem

![[Theorem on the general form of a fundamental matrix#^thm]]

### Proof

![[Theorem on the general form of a fundamental matrix#^proof]]

## Answer outline (what to say, in order)

1. The statement of Theorem 4.2.5.
2. ① Any fundamental $\Phi_1=\Phi\tilde C$ (Theorem 4.2.4), $\det\tilde C\neq0$.
3. ② Any $\Phi\mathbb{A}$ with $\det\mathbb{A}\neq0$ is fundamental.

## What else they may ask

- Application: the justification of the real fundamental matrix ([[Lec15.pdf#page=34|L15, sl. 34]]).

## Typical mistakes

- Both inclusions are needed: every fundamental matrix has the form $\Phi\tilde C$, and every $\Phi\mathbb{A}$ with $\det\mathbb{A}\neq0$ is fundamental ([[Lec15.pdf#page=21|L15, sl. 21]], [[Lec15.pdf#page=22|sl. 22]]).
- The matrix $\mathbb{A}$ is constant ([[Lec15.pdf#page=20|L15, sl. 20]]).

## Related questions

- [[Q56 General solution of a homogeneous linear system]] — General solution of a homogeneous linear system.
- [[Q58 Theorem on properties of the fundamental matrix]] — The theorem on the properties of a fundamental matrix.
- [[Q61 Justification of Euler's method for linear systems]] — Justification of Euler's method for linear systems.

## Flashcards

#flashcards/ode

The general form of a fundamental matrix (Theorem 4.2.5)?::$\Phi(t)\mathbb{A}$, $\mathbb{A}$ is a constant $n\times n$, $\det\mathbb{A}\neq0$ ([[Lec15.pdf#page=20|L15, sl. 20]])

## Sources

- [[Lec15.pdf#page=20|L15, sl. 20]] · [[Lec15-en#^s20|transcript Lec15, slide 20]]
- [[Lec15.pdf#page=21|L15, sl. 21]] · [[Lec15-en#^s21|transcript Lec15, slide 21]]
- [[Lec15.pdf#page=22|L15, sl. 22]] · [[Lec15-en#^s22|transcript Lec15, slide 22]]
- [[Lec15.pdf#page=34|L15, sl. 34]] · [[Lec15-en#^s34|transcript Lec15, slide 34]]

Notes: [[Theorem on the general form of a fundamental matrix]]
