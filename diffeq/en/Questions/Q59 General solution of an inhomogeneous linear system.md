---
type: exam-question
id: Q59
number: 59
original: "Общее решение линейной неоднородной системы."
topic: "[[Theorem on the general solution of an inhomogeneous linear system]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec14.pdf#page=5]]", "[[Lec14-en#^s5]]", "[[Lec15.pdf#page=24]]", "[[Lec15-en#^s24]]", "[[Lec15.pdf#page=25]]", "[[Lec15-en#^s25]]", "[[Lec15.pdf#page=26]]", "[[Lec15-en#^s26]]", "[[Lec16.pdf#page=16]]", "[[Lec16-en#^s16]]"]
prereqs: ["[[Inhomogeneous linear system]]", "[[Theorem on the general solution of an inhomogeneous linear system]]"]
status: draft
confidence: high
time_to_answer: "4 min"
---
# Q59. General solution of an inhomogeneous linear system.

> [!abstract] Answer in 30 seconds
> For the system (4.3.1) $\frac{dx}{dt}=\mathbb{P}x+Q$ and the homogeneous system (4.3.2) $\frac{dx}{dt}=\mathbb{P}x$: if $\varphi$ is a solution of (4.3.1) and $\Phi$ is a fundamental matrix of (4.3.2), then every solution of (4.3.1) can be written uniquely as $x=\Phi(t)c+\varphi(t)$ (Theorem 4.3.1) ([[Lec15.pdf#page=24|L15, sl. 24]]). Proof: $x-\varphi$ solves the homogeneous system; then Theorem 4.2.4 applies ([[Lec15.pdf#page=25|L15, sl. 25]]).

## Detailed answer

### Definitions

![[Inhomogeneous linear system#^def]]

### Theorem

![[Theorem on the general solution of an inhomogeneous linear system#^thm]]

### Proof

![[Theorem on the general solution of an inhomogeneous linear system#^proof]]

## Answer outline (what to say, in order)

1. The systems (4.3.1) and (4.3.2).
2. The statement of Theorem 4.3.1.
3. $x-\varphi$ is a solution of the homogeneous system.
4. Theorem 4.2.4 ⇒ a unique $c$.

## What else they may ask

- How to find a particular solution — Lagrange's method for systems, Q60 ([[Lec15.pdf#page=26|L15, sl. 26]]).
- An example with $\mathbb{A}=\begin{pmatrix}1&2\\ 2&1\end{pmatrix}$ ([[Lec16.pdf#page=16|L16, sl. 16]]).
- The analogue for an ILDE-$n$ is Theorem 3.4.1 ([[Lec14.pdf#page=5|L14, sl. 5]]).

## Typical mistakes

- The last step on the board relies on Theorem 4.2.4 without citing it explicitly ([[Lec15.pdf#page=25|L15, sl. 25]]).

## Related questions

- [[Q56 General solution of a homogeneous linear system]] — General solution of a homogeneous linear system.
- [[Q60 Justification of Lagrange's method for linear systems]] — Justification of Lagrange's method for linear systems (the method of variation of an arbitrary constant).
- [[Q50 General solution of an ILDE-n]] — General solution of an inhomogeneous linear differential equation of order n.

## Flashcards

#flashcards/ode

The general solution of an inhomogeneous linear system?::$x=\Phi(t)c+\varphi(t)$, where $\varphi$ is a particular solution and $\Phi$ is a fundamental matrix of the homogeneous system ([[Lec15.pdf#page=24|L15, sl. 24]])

## Sources

- [[Lec14.pdf#page=5|L14, sl. 5]] · [[Lec14-en#^s5|transcript Lec14, slide 5]]
- [[Lec15.pdf#page=24|L15, sl. 24]] · [[Lec15-en#^s24|transcript Lec15, slide 24]]
- [[Lec15.pdf#page=25|L15, sl. 25]] · [[Lec15-en#^s25|transcript Lec15, slide 25]]
- [[Lec15.pdf#page=26|L15, sl. 26]] · [[Lec15-en#^s26|transcript Lec15, slide 26]]
- [[Lec16.pdf#page=16|L16, sl. 16]] · [[Lec16-en#^s16|transcript Lec16, slide 16]]

Notes: [[Inhomogeneous linear system]], [[Theorem on the general solution of an inhomogeneous linear system]]
