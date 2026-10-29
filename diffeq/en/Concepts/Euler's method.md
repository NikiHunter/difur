---
id: euler-method
type: method
aliases: [justification of Euler's method, Euler's method for an HLDE-n]
tags: [ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=3]]", "[[Lec13-en#^s3]]", "[[Lec13.pdf#page=4]]", "[[Lec13-en#^s4]]", "[[Lec13.pdf#page=15]]", "[[Lec13-en#^s15]]", "[[Lec13.pdf#page=16]]", "[[Lec13-en#^s16]]", "[[Lec13.pdf#page=17]]", "[[Lec13-en#^s17]]"]
prereqs: ["[[Homogeneous linear equation with constant coefficients]]", "[[Characteristic polynomial]]", "[[Lemma on a multiple root of the characteristic polynomial]]", "[[Lemma on linear independence of quasi-monomials]]", "[[Real fundamental system of solutions]]", "[[Theorem on the general solution of an HLDE-n]]"]
used_in: []
status: verified
---
# Euler's method

Applies to a [[Homogeneous linear equation with constant coefficients|homogeneous linear equation of order $n$ with constant coefficients]] $L(x)=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx=0$; the goal is to find an FSS (by [[Theorem on the general solution of an HLDE-n|Theorem 3.2.4]] that is enough). ([[Lec13.pdf#page=15|L13, sl. 15]], [[Lec13.pdf#page=4|sl. 4]])

> [!tip] Justification of Euler's method (slide)
> 1. Find all roots of the characteristic polynomial $p_n(\lambda)$;
> 2. $\forall i$ $\lambda_i\in\mathbb{R}$ and $\lambda_1\neq\lambda_2\neq\dots\neq\lambda_n$. Then the functions $e^{\lambda_1t},\dots,e^{\lambda_nt}$ form an FSS.
> 3. $\forall i$ $\lambda_i\in\mathbb{R}$ and $\lambda_0$ is a root of multiplicity $m>1$. Then the $m$ functions $e^{\lambda_0t},te^{\lambda_0t},t^2e^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}$ are linearly independent solutions of the equation.
> 4. $\lambda_0=\alpha\pm\beta i$ is a pair of complex roots of $p_n(\lambda)$. Then the functions $e^{\alpha t}\cos(\beta t)$ and $e^{\alpha t}\sin(\beta t)$ are linearly independent solutions of the equation.
> 5. $\lambda_0=\alpha\pm\beta i$ is a pair of complex roots of $p_n(\lambda)$ of multiplicity $m>1$. Then the $2m$ functions $e^{\alpha t}\cos(\beta t),\ e^{\alpha t}\sin(\beta t),\ te^{\alpha t}\cos(\beta t),\ te^{\alpha t}\sin(\beta t),\ \dots,\ t^{m-1}e^{\alpha t}\cos(\beta t),\ t^{m-1}e^{\alpha t}\sin(\beta t)$ are linearly independent solutions of the equation.
>
> ([[Lec13.pdf#page=16|L13, sl. 16]])

^algo

Lecture goal: “We give a number of statements justifying Euler's method” — these are [[Characteristic polynomial|Lemma 3.3.1]], [[Lemma on a multiple root of the characteristic polynomial|Lemma 3.3.2]], [[Lemma on linear independence of quasi-monomials|Lemma 3.3.3]], [[Real fundamental system of solutions|Lemma 3.3.4]] and the analysis of a pair of complex roots. ([[Lec13.pdf#page=3|L13, sl. 3]], [[Lec13.pdf#page=17|sl. 17]])

> [!gap] Items 2–5 on the slide are given without proofs
> On slide 16 the statements are listed without derivation; the slides do not state which lemma proves which item. Item 5 (multiple complex roots) is not treated separately.

> [!external] Addition beyond the lecture material
> The items are usually derived as follows: item 2 — Lemmas 3.3.1 and 3.3.3; item 3 — Lemmas 3.3.2 and 3.3.3; item 4 — Lemma 3.3.4 with $y_{1,2}=e^{(\alpha\pm i\beta)t}$ (board 17); item 5 — Lemma 3.3.2 for a complex root, Lemma 3.3.3 and Lemma 3.3.4 applied pairwise to $t^ke^{(\alpha\pm i\beta)t}$. Taking all roots together gives $n$ functions (the multiplicities add up to $n$).
> Status: needs-check; this is not in the slides.
