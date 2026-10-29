---
type: exam-question
id: Q61
number: 61
original: "Обоснование метода Эйлера для линейных систем."
topic: "[[Euler's method for linear systems]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec13.pdf#page=12]]", "[[Lec13-en#^s12]]", "[[Lec13.pdf#page=16]]", "[[Lec13-en#^s16]]", "[[Lec15.pdf#page=29]]", "[[Lec15-en#^s29]]", "[[Lec15.pdf#page=30]]", "[[Lec15-en#^s30]]", "[[Lec15.pdf#page=31]]", "[[Lec15-en#^s31]]", "[[Lec15.pdf#page=32]]", "[[Lec15-en#^s32]]", "[[Lec15.pdf#page=33]]", "[[Lec15-en#^s33]]", "[[Lec15.pdf#page=34]]", "[[Lec15-en#^s34]]", "[[Lec15.pdf#page=35]]", "[[Lec15-en#^s35]]", "[[Lec16.pdf#page=14]]", "[[Lec16-en#^s14]]", "[[Lec16.pdf#page=15]]", "[[Lec16-en#^s15]]", "[[Lec16.pdf#page=16]]", "[[Lec16-en#^s16]]"]
prereqs: ["[[Homogeneous linear system with a constant matrix]]", "[[Euler's method for linear systems]]", "[[Example — system with matrix ((1, 2), (2, 1)) and right-hand side (eᵗ, 0)]]"]
status: draft
confidence: low
time_to_answer: "8 min"
---
# Q61. Justification of Euler's method for linear systems.

> [!abstract] Answer in 30 seconds
> For $\frac{dx}{dt}=\mathbb{A}x$ with a constant $\mathbb{A}$ we look for solutions $x=\gamma e^{\lambda t}$: this is a solution $\Leftrightarrow$ $\mathbb{A}\gamma=\lambda\gamma$, i.e. $\lambda$ is a root of $\det(\mathbb{A}-\lambda\mathbb{E})=0$ and $\gamma$ is an eigenvector ([[Lec15.pdf#page=29|L15, sl. 29]], [[Lec15.pdf#page=30|sl. 30]]). Simple real $\lambda_i$: $\Phi=(\gamma_1e^{\lambda_1t}\ \dots\ \gamma_ne^{\lambda_nt})$ ([[Lec15.pdf#page=31|L15, sl. 31]]); a complex pair: $\mathrm{Re}$ and $\mathrm{Im}$ are solutions $\gamma e^{\lambda t}$, $\Psi=\Phi C$ with $\det C=-\frac1{2i}\neq0$ ([[Lec15.pdf#page=32|L15, sl. 32]], [[Lec15.pdf#page=34|sl. 34]]); multiplicity $k$: a solution of the form $(\gamma_1(t),\dots,\gamma_n(t))^Te^{\lambda t}$ with polynomials of degree $\le k-1$ ([[Lec15.pdf#page=35|L15, sl. 35]]).

## Detailed answer

### Definitions

![[Homogeneous linear system with a constant matrix#^def]]

### Proof

![[Euler's method for linear systems#^proof]]

### Method

![[Euler's method for linear systems#^idea]]

![[Euler's method for linear systems#^algo]]

### Example

![[Example — system with matrix ((1, 2), (2, 1)) and right-hand side (eᵗ, 0)#^example]]

> [!gap] Cases 1 and 3 without proofs
> The linear independence of $\gamma_ie^{\lambda_it}$ (case 1) and the claim about the rank $nk-k$ (case 3) are not proved on the slides ([[Lec15.pdf#page=31|L15, sl. 31]], [[Lec15.pdf#page=35|sl. 35]]).

## Answer outline (what to say, in order)

1. A constant matrix $\mathbb{A}$, solutions $\gamma e^{\lambda t}$.
2. Eigenvalues: $\det(\mathbb{A}-\lambda\mathbb{E})=0$.
3. Case 1: simple real ones.
4. Case 2: a complex pair, passing to the real $\Psi=\Phi C$.
5. Case 3: multiple eigenvalues, polynomials of degree $\le k-1$.
6. Example $\lambda=3,-1$.

## What else they may ask

- Example: $\lambda=3,-1$, $\Phi=\begin{pmatrix}e^{3t}&-e^{-t}\\ e^{3t}&e^{-t}\end{pmatrix}$ ([[Lec16.pdf#page=15|L16, sl. 15]]).
- The analogue for an HLDE-$n$: Euler's method and Lemma 3.3.4 ([[Lec13.pdf#page=16|L13, sl. 16]], [[Lec13.pdf#page=12|sl. 12]]).

## Typical mistakes

- For a complex $\lambda$ the eigenvector $\gamma$ is complex (the slide has $\gamma\in\mathbb{R}^n$) ⟦M-L15P29⟧ ([[Lec15.pdf#page=29|L15, sl. 29]]).
- The notations in the case of multiple eigenvalues on the slide disagree ⟦A-L15P35⟧ ([[Lec15.pdf#page=35|L15, sl. 35]]).

## Related questions

- [[Q49 Justification of Euler's method]] — Justification of Euler's method.
- [[Q57 General form of a fundamental matrix]] — The general form of a fundamental matrix.
- [[Q60 Justification of Lagrange's method for linear systems]] — Justification of Lagrange's method for linear systems (the method of variation of an arbitrary constant).
- [[Q48 Real fundamental system]] — Passing to a real FSS.

## Flashcards

#flashcards/ode

When is $\gamma e^{\lambda t}$ a solution of the system $x'=\mathbb{A}x$?::When $\mathbb{A}\gamma=\lambda\gamma$: $\lambda$ is an eigenvalue and $\gamma\neq0$ is an eigenvector ([[Lec15.pdf#page=29|L15, sl. 29]])
The fundamental matrix for simple real eigenvalues?::$\Phi(t)=(\gamma_1e^{\lambda_1t}\ \dots\ \gamma_ne^{\lambda_nt})$ ([[Lec15.pdf#page=31|L15, sl. 31]])

## Sources

- [[Lec13.pdf#page=12|L13, sl. 12]] · [[Lec13-en#^s12|transcript Lec13, slide 12]]
- [[Lec13.pdf#page=16|L13, sl. 16]] · [[Lec13-en#^s16|transcript Lec13, slide 16]]
- [[Lec15.pdf#page=29|L15, sl. 29]] · [[Lec15-en#^s29|transcript Lec15, slide 29]]
- [[Lec15.pdf#page=30|L15, sl. 30]] · [[Lec15-en#^s30|transcript Lec15, slide 30]]
- [[Lec15.pdf#page=31|L15, sl. 31]] · [[Lec15-en#^s31|transcript Lec15, slide 31]]
- [[Lec15.pdf#page=32|L15, sl. 32]] · [[Lec15-en#^s32|transcript Lec15, slide 32]]
- [[Lec15.pdf#page=33|L15, sl. 33]] · [[Lec15-en#^s33|transcript Lec15, slide 33]]
- [[Lec15.pdf#page=34|L15, sl. 34]] · [[Lec15-en#^s34|transcript Lec15, slide 34]]
- [[Lec15.pdf#page=35|L15, sl. 35]] · [[Lec15-en#^s35|transcript Lec15, slide 35]]
- [[Lec16.pdf#page=14|L16, sl. 14]] · [[Lec16-en#^s14|transcript Lec16, slide 14]]
- [[Lec16.pdf#page=15|L16, sl. 15]] · [[Lec16-en#^s15|transcript Lec16, slide 15]]
- [[Lec16.pdf#page=16|L16, sl. 16]] · [[Lec16-en#^s16|transcript Lec16, slide 16]]

Notes: [[Homogeneous linear system with a constant matrix]], [[Euler's method for linear systems]], [[Example — system with matrix ((1, 2), (2, 1)) and right-hand side (eᵗ, 0)]]
