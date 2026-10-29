---
type: exam-question
id: Q51
number: 51
original: "Обоснование метода Лагранжа (метода вариации произвольных постоянных)."
topic: "[[Lagrange's method]]"
tags: [exam, ode/linear-inhomogeneous]
sources: ["[[Lec14.pdf#page=3]]", "[[Lec14-en#^s3]]", "[[Lec14.pdf#page=5]]", "[[Lec14-en#^s5]]", "[[Lec14.pdf#page=7]]", "[[Lec14-en#^s7]]", "[[Lec14.pdf#page=8]]", "[[Lec14-en#^s8]]", "[[Lec14.pdf#page=9]]", "[[Lec14-en#^s9]]", "[[Lec15.pdf#page=26]]", "[[Lec15-en#^s26]]"]
prereqs: ["[[Theorem justifying Lagrange's method]]", "[[Lagrange's method]]", "[[Example — Lagrange's method for n = 2]]"]
status: draft
confidence: high
time_to_answer: "8 min"
---
# Q51. Justification of Lagrange's method (the method of variation of arbitrary constants).

> [!abstract] Answer in 30 seconds
> Theorem 3.4.2: if $\alpha_1,\dots,\alpha_n\in C^1(a,b)$ satisfy the system $\sum_i\alpha_i'y_i^{(k)}=0$ for $k=0,\dots,n-2$ and $\sum_i\alpha_i'y_i^{(n-1)}=q$, where $y_1,\dots,y_n$ is an FSS of (3.4.2), then $\psi=\alpha_1y_1+\dots+\alpha_ny_n$ is a solution of (3.4.1) ([[Lec14.pdf#page=7|L14, sl. 7]]). Proof: in $\psi',\dots,\psi^{(n-1)}$ the terms with $\alpha_i'$ are 0, in $\psi^{(n)}$ they equal $q$; substitution gives $\sum\alpha_iL(y_i)+q=q$ ([[Lec14.pdf#page=8|L14, sl. 8]], [[Lec14.pdf#page=9|sl. 9]]).

## Detailed answer

### Theorem

![[Theorem justifying Lagrange's method#^thm]]

### Proof

![[Theorem justifying Lagrange's method#^proof]]

### Method

![[Lagrange's method#^algo]]

### Example

![[Example — Lagrange's method for n = 2#^example]]

> [!gap] Solvability of the system for $\alpha_i'$
> The slides do not discuss why the system of Theorem 3.4.2 is solvable ([[Lec14.pdf#page=7|L14, sl. 7]]).

## Answer outline (what to say, in order)

1. The idea: look for $\psi=\sum\alpha_i(t)y_i$.
2. The system for $\alpha_i'$ (Theorem 3.4.2).
3. Successive derivatives of $\psi$: the terms with $\alpha_i'$ give 0, and in $\psi^{(n)}$ they give $q$.
4. Substitution: $L(\psi)=q$.
5. Example $n=2$ (Cramer's rule).

## What else they may ask

- Example $n=2$ ([[Lec14.pdf#page=9|L14, sl. 9]]).
- The general solution — by Theorem 3.4.1 ([[Lec14.pdf#page=5|L14, sl. 5]]).
- Lagrange's method for systems — Q60 ([[Lec15.pdf#page=26|L15, sl. 26]]).

## Typical mistakes

- In the example $n=2$ the board has a wrong sign: the correct form is $\alpha_2'=+\frac{x_1f}{W}$ ⟦M-L14P09⟧ ([[Lec14.pdf#page=9|L14, sl. 9]]).
- The lecture goal speaks of constant coefficients, but Theorem 3.4.2 holds for variable $p_i(t)$ as well ⟦A-L14P03⟧ ([[Lec14.pdf#page=3|L14, sl. 3]]).

## Related questions

- [[Q50 General solution of an ILDE-n]] — General solution of an inhomogeneous linear differential equation of order n.
- [[Q60 Justification of Lagrange's method for linear systems]] — Justification of Lagrange's method for linear systems (the method of variation of an arbitrary constant).
- [[Q45 Theorem on the general solution of an HLDE-n]] — The theorem on the general solution of an HLDE-n.

## Flashcards

#flashcards/ode

The system for $\alpha_i'$ in Lagrange's method?::$\sum\alpha_i'y_i^{(k)}=0$, $k=0,\dots,n-2$; $\sum\alpha_i'y_i^{(n-1)}=q$ ([[Lec14.pdf#page=7|L14, sl. 7]])
$\alpha_1'$, $\alpha_2'$ for $n=2$?::$\alpha_1'=-\frac{x_2f}{W}$, $\alpha_2'=+\frac{x_1f}{W}$, $W=x_1x_2'-x_2x_1'$ (the sign of $\alpha_2'$ on the board is wrong) ([[Lec14.pdf#page=9|L14, sl. 9]])

## Sources

- [[Lec14.pdf#page=3|L14, sl. 3]] · [[Lec14-en#^s3|transcript Lec14, slide 3]]
- [[Lec14.pdf#page=5|L14, sl. 5]] · [[Lec14-en#^s5|transcript Lec14, slide 5]]
- [[Lec14.pdf#page=7|L14, sl. 7]] · [[Lec14-en#^s7|transcript Lec14, slide 7]]
- [[Lec14.pdf#page=8|L14, sl. 8]] · [[Lec14-en#^s8|transcript Lec14, slide 8]]
- [[Lec14.pdf#page=9|L14, sl. 9]] · [[Lec14-en#^s9|transcript Lec14, slide 9]]
- [[Lec15.pdf#page=26|L15, sl. 26]] · [[Lec15-en#^s26|transcript Lec15, slide 26]]

Notes: [[Theorem justifying Lagrange's method]], [[Lagrange's method]], [[Example — Lagrange's method for n = 2]]
