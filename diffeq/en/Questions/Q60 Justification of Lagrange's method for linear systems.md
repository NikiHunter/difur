---
type: exam-question
id: Q60
number: 60
original: "Обоснование метода Лагранжа для линейных систем (метод вариации произвольной постоянной)."
topic: "[[Lagrange's method for linear systems]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec14.pdf#page=7]]", "[[Lec14-en#^s7]]", "[[Lec15.pdf#page=23]]", "[[Lec15-en#^s23]]", "[[Lec15.pdf#page=26]]", "[[Lec15-en#^s26]]", "[[Lec15.pdf#page=27]]", "[[Lec15-en#^s27]]", "[[Lec15.pdf#page=28]]", "[[Lec15-en#^s28]]", "[[Lec16.pdf#page=14]]", "[[Lec16-en#^s14]]", "[[Lec16.pdf#page=15]]", "[[Lec16-en#^s15]]", "[[Lec16.pdf#page=16]]", "[[Lec16-en#^s16]]"]
prereqs: ["[[Theorem on properties of the fundamental matrix]]", "[[Lagrange's method for linear systems]]", "[[Example — Lagrange's method for a system with n = 1]]", "[[Example — system with matrix ((1, 2), (2, 1)) and right-hand side (eᵗ, 0)]]"]
status: draft
confidence: high
time_to_answer: "6 min"
---
# Q60. Justification of Lagrange's method for linear systems (the method of variation of an arbitrary constant).

> [!abstract] Answer in 30 seconds
> We look for a particular solution of system (4.3.1) in the form $\varphi=\Phi(t)\alpha(t)$, where $\Phi$ is a fundamental matrix of (4.3.2), $\alpha\in C^1$; substitution with $\frac{d\Phi}{dt}=\mathbb{P}\Phi$ gives $\Phi\frac{d\alpha}{dt}=Q$; since $\det\Phi\neq0$, $\frac{d\alpha}{dt}=\Phi^{-1}Q$ and $\varphi=\Phi\int\Phi^{-1}Q\,dt$ ([[Lec15.pdf#page=26|L15, sl. 26]]). For $n=1$ we get the formula for the first-order linear equation ([[Lec15.pdf#page=27|L15, sl. 27]], [[Lec15.pdf#page=28|sl. 28]]).

## Detailed answer

### Theorem

![[Theorem on properties of the fundamental matrix#^thm]]

### Method

![[Lagrange's method for linear systems#^algo]]

### Example

![[Example — Lagrange's method for a system with n = 1#^example]]

![[Example — system with matrix ((1, 2), (2, 1)) and right-hand side (eᵗ, 0)#^example]]

## Answer outline (what to say, in order)

1. The form of the particular solution $\varphi=\Phi\alpha$.
2. Substitution and Theorem 4.2.6: $\Phi\alpha'=Q$.
3. Invertibility of $\Phi$ ⇒ $\alpha'=\Phi^{-1}Q$.
4. The formula $\varphi=\Phi\int\Phi^{-1}Q\,dt$ and the general solution $\Phi c+\varphi$.
5. Example $n=1$.

## What else they may ask

- An example with $\mathbb{A}=\begin{pmatrix}1&2\\ 2&1\end{pmatrix}$, $Q=(e^t,0)^T$ ([[Lec16.pdf#page=14|L16, sl. 14]], [[Lec16.pdf#page=16|sl. 16]]).
- Lagrange's method for an ILDE-$n$ — Q51 ([[Lec14.pdf#page=7|L14, sl. 7]]).

## Typical mistakes

- The general solution is obtained as $\Phi c+\varphi$ (Theorem 4.3.1), as in the example $n=1$ ([[Lec15.pdf#page=28|L15, sl. 28]]).
- The invertibility of $\Phi(t)$ comes from $\det\Phi(t)\neq0$ ([[Lec15.pdf#page=26|L15, sl. 26]]).

## Related questions

- [[Q59 General solution of an inhomogeneous linear system]] — General solution of an inhomogeneous linear system.
- [[Q51 Justification of Lagrange's method]] — Justification of Lagrange's method (the method of variation of arbitrary constants).
- [[Q12 First-order linear equation]] — First-order linear equation.
- [[Q58 Theorem on properties of the fundamental matrix]] — The theorem on the properties of a fundamental matrix.

## Flashcards

#flashcards/ode

The particular-solution formula in Lagrange's method for systems?::$\varphi=\Phi\int\Phi^{-1}Q\,dt$ ([[Lec15.pdf#page=26|L15, sl. 26]])

## Sources

- [[Lec14.pdf#page=7|L14, sl. 7]] · [[Lec14-en#^s7|transcript Lec14, slide 7]]
- [[Lec15.pdf#page=23|L15, sl. 23]] · [[Lec15-en#^s23|transcript Lec15, slide 23]]
- [[Lec15.pdf#page=26|L15, sl. 26]] · [[Lec15-en#^s26|transcript Lec15, slide 26]]
- [[Lec15.pdf#page=27|L15, sl. 27]] · [[Lec15-en#^s27|transcript Lec15, slide 27]]
- [[Lec15.pdf#page=28|L15, sl. 28]] · [[Lec15-en#^s28|transcript Lec15, slide 28]]
- [[Lec16.pdf#page=14|L16, sl. 14]] · [[Lec16-en#^s14|transcript Lec16, slide 14]]
- [[Lec16.pdf#page=15|L16, sl. 15]] · [[Lec16-en#^s15|transcript Lec16, slide 15]]
- [[Lec16.pdf#page=16|L16, sl. 16]] · [[Lec16-en#^s16|transcript Lec16, slide 16]]

Notes: [[Theorem on properties of the fundamental matrix]], [[Lagrange's method for linear systems]], [[Example — Lagrange's method for a system with n = 1]], [[Example — system with matrix ((1, 2), (2, 1)) and right-hand side (eᵗ, 0)]]
