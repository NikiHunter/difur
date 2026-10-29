---
type: exam-question
id: Q50
number: 50
original: "Общее решение линейного неоднородного дифференциального уравнения порядка n."
topic: "[[Theorem on the general solution of an ILDE-n]]"
tags: [exam, ode/linear-inhomogeneous]
sources: ["[[Lec14.pdf#page=4]]", "[[Lec14-en#^s4]]", "[[Lec14.pdf#page=5]]", "[[Lec14-en#^s5]]", "[[Lec14.pdf#page=6]]", "[[Lec14-en#^s6]]", "[[Lec14.pdf#page=7]]", "[[Lec14-en#^s7]]", "[[Lec15.pdf#page=24]]", "[[Lec15-en#^s24]]"]
prereqs: ["[[Inhomogeneous linear equation of order n]]", "[[Theorem on the general solution of an ILDE-n]]"]
status: draft
confidence: high
time_to_answer: "4 min"
---
# Q50. General solution of an inhomogeneous linear differential equation of order n.

> [!abstract] Answer in 30 seconds
> For an ILDE-$n$ (3.4.1) with the corresponding homogeneous equation (3.4.2) ([[Lec14.pdf#page=4|L14, sl. 4]]): if $y_1,\dots,y_n$ is an FSS of (3.4.2) and $\psi$ is a particular solution of (3.4.1), then every solution of (3.4.1) can be written uniquely as $x=\psi+c_1y_1+\dots+c_ny_n$ (Theorem 3.4.1) ([[Lec14.pdf#page=5|L14, sl. 5]]). Proof: $x-\psi$ is a solution of the homogeneous equation; then the theorem on the general solution of an HLDE-$n$ applies ([[Lec14.pdf#page=6|L14, sl. 6]]).

## Detailed answer

### Definitions

![[Inhomogeneous linear equation of order n#^def]]

### Theorem

![[Theorem on the general solution of an ILDE-n#^thm]]

### Proof

![[Theorem on the general solution of an ILDE-n#^proof]]

## Answer outline (what to say, in order)

1. The equations (3.4.1) and (3.4.2).
2. The statement of Theorem 3.4.1.
3. The difference $(**)-(*)$: $x-\psi$ solves the homogeneous equation.
4. Theorem 3.2.4 ⇒ a unique set $c_i$.

## What else they may ask

- How to find a particular solution — Lagrange's method, Q51 ([[Lec14.pdf#page=7|L14, sl. 7]]).
- The analogue for systems is Theorem 4.3.1 ([[Lec15.pdf#page=24|L15, sl. 24]]).

## Typical mistakes

- The uniqueness of the constants comes from the theorem on the general solution of the homogeneous equation ([[Lec14.pdf#page=6|L14, sl. 6]]).

## Related questions

- [[Q45 Theorem on the general solution of an HLDE-n]] — The theorem on the general solution of an HLDE-n.
- [[Q51 Justification of Lagrange's method]] — Justification of Lagrange's method (the method of variation of arbitrary constants).
- [[Q59 General solution of an inhomogeneous linear system]] — General solution of an inhomogeneous linear system.

## Flashcards

#flashcards/ode

The general solution of an ILDE-$n$ (Theorem 3.4.1)?::$x=\psi+c_1y_1+\dots+c_ny_n$, where $\psi$ is a particular solution and $y_i$ is an FSS of the homogeneous equation ([[Lec14.pdf#page=5|L14, sl. 5]])

## Sources

- [[Lec14.pdf#page=4|L14, sl. 4]] · [[Lec14-en#^s4|transcript Lec14, slide 4]]
- [[Lec14.pdf#page=5|L14, sl. 5]] · [[Lec14-en#^s5|transcript Lec14, slide 5]]
- [[Lec14.pdf#page=6|L14, sl. 6]] · [[Lec14-en#^s6|transcript Lec14, slide 6]]
- [[Lec14.pdf#page=7|L14, sl. 7]] · [[Lec14-en#^s7|transcript Lec14, slide 7]]
- [[Lec15.pdf#page=24|L15, sl. 24]] · [[Lec15-en#^s24|transcript Lec15, slide 24]]

Notes: [[Inhomogeneous linear equation of order n]], [[Theorem on the general solution of an ILDE-n]]
