---
type: practice
id: practice-17
tags: [practice, added-by-claude, ode/linear-inhomogeneous]
added_by: claude
status: checked-with-sympy
---
# Practice 17 — Undetermined coefficients

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).
>
> This technique is **not part of the lecture course** — it is an addition for practice.

Theory: [[Inhomogeneous linear equation of order n]], [[Lagrange's method]].

For a right-hand side $P(x)e^{\alpha x}$ one looks for a particular solution $x^{s}Q(x)e^{\alpha x}$, where $s$ is the multiplicity of $\alpha$ as a root of the characteristic polynomial. Lagrange's method gives the same result.

## Problem 17.1

Find the general solution of $y''-3y'+2y=4x$; look for a particular solution by undetermined coefficients.

**Answer:** $y=C_1e^{x}+C_2e^{2x}+2x+3$

> [!tip]- Solution
> 1. The right-hand side is a quasi-polynomial; look for a particular solution of the form $\tilde y=ax+b$.
> 2. Substitute and compare the coefficients: $-3a+2(ax+b)=4x\Rightarrow a=2,\ b=3$.
> 3. The general solution: $y=C_1e^{x}+C_2e^{2x}+2x+3$.

## Problem 17.2

Find the general solution of $y''+y=x^{2}$; look for a particular solution by undetermined coefficients.

**Answer:** $y=C_1\cos x+C_2\sin x+x^{2}-2$

> [!tip]- Solution
> 1. The right-hand side is a quasi-polynomial; look for a particular solution of the form $\tilde y=ax^{2}+bx+c$.
> 2. Substitute and compare the coefficients: $2a+ax^{2}+bx+c=x^{2}\Rightarrow a=1,\ b=0,\ c=-2$.
> 3. The general solution: $y=C_1\cos x+C_2\sin x+x^{2}-2$.

## Problem 17.3

Find the general solution of $y''-y=e^{2x}$; look for a particular solution by undetermined coefficients.

**Answer:** $y=C_1e^{x}+C_2e^{-x}+\dfrac{e^{2x}}{3}$

> [!tip]- Solution
> 1. The right-hand side is a quasi-polynomial; look for a particular solution of the form $\tilde y=ae^{2x}$.
> 2. Substitute and compare the coefficients: $4a-a=1,\ a=\tfrac13$.
> 3. The general solution: $y=C_1e^{x}+C_2e^{-x}+\tfrac13e^{2x}$.

## Problem 17.4

Find the general solution of $y''-y=e^{x}$; look for a particular solution by undetermined coefficients.

**Answer:** $y=C_1e^{x}+C_2e^{-x}+\dfrac{x}{2}e^{x}$

> [!tip]- Solution
> 1. The exponent $\alpha=1$ is a root of the characteristic polynomial, hence the factor $x$ (resonance).
> 2. The right-hand side is a quasi-polynomial; look for a particular solution of the form $\tilde y=axe^{x}$.
> 3. Substitute and compare the coefficients: $2ae^{x}=e^{x},\ a=\tfrac12$.
> 4. The general solution: $y=C_1e^{x}+C_2e^{-x}+\tfrac12xe^{x}$.

## Problem 17.5

Find the general solution of $y''+y=\cos x$; look for a particular solution by undetermined coefficients.

**Answer:** $y=C_1\cos x+C_2\sin x+\dfrac{x}{2}\sin x$

> [!tip]- Solution
> 1. The exponent $\alpha=i$ is a root of the characteristic polynomial, hence the factor $x$ (resonance).
> 2. The right-hand side is a quasi-polynomial; look for a particular solution of the form $\tilde y=x(a\cos x+b\sin x)$.
> 3. Substitute and compare the coefficients: $-2a\sin x+2b\cos x=\cos x\Rightarrow a=0,\ b=\tfrac12$.
> 4. The general solution: $y=C_1\cos x+C_2\sin x+\tfrac12x\sin x$.

## Problem 17.6

Find the general solution of $y''+2y'+y=e^{-x}$; look for a particular solution by undetermined coefficients.

**Answer:** $y=(C_1+C_2x)e^{-x}+\dfrac{x^{2}}{2}e^{-x}$

> [!tip]- Solution
> 1. The exponent $\alpha=-1\ (k=2)$ is a root of the characteristic polynomial, hence the factor $x$ (resonance).
> 2. The right-hand side is a quasi-polynomial; look for a particular solution of the form $\tilde y=ax^{2}e^{-x}$.
> 3. Substitute and compare the coefficients: $2ae^{-x}=e^{-x},\ a=\tfrac12$.
> 4. The general solution: $y=(C_1+C_2x)e^{-x}+\tfrac12x^{2}e^{-x}$.
