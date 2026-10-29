---
type: practice
id: practice-11
tags: [practice, added-by-claude, ode/extension]
added_by: claude
status: checked-with-sympy
---
# Practice 11 — Extension and complete solutions

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Extension of a solution]], [[Complete solution]], [[Theorem on a complete solution and a compact set]].

## Problem 11.1

Find the complete solution of the Cauchy problem $y'=y^{2}$, $y(0)=1$ and its interval of existence.

**Answer:** $y=\dfrac{1}{1-x}$, $-\infty<x<1$

> [!tip]- Solution
> 1. Separate the variables: $\dfrac{dy}{y^{2}}=dx$.
> 2. Integrate: $-\dfrac1y=x-1$.
> 3. Solve for $y$: $y=\dfrac{1}{1-x}$.
> 4. The solution blows up: $\lim_{x\to1-0}y(x)=+\infty$; it leaves every compact set (Theorem 2.6.3).

## Problem 11.2

Find the complete solution of the Cauchy problem $y'=1+y^{2}$, $y(0)=0$ and its interval of existence.

**Answer:** $y=\tan x$, $-\dfrac{\pi}{2}<x<\dfrac{\pi}{2}$

> [!tip]- Solution
> 1. Separate the variables: $\dfrac{dy}{1+y^{2}}=dx$.
> 2. Integrate: $\arctan y=x$.
> 3. Solve for $y$: $y=\tan x$.
> 4. The solution blows up: $\lim_{x\to\pm\pi/2}|y(x)|=+\infty$; it leaves every compact set (Theorem 2.6.3).

## Problem 11.3

Find the complete solution of the Cauchy problem $y'=-y^{2}$, $y(0)=1$ and its interval of existence.

**Answer:** $y=\dfrac{1}{1+x}$, $-1<x<+\infty$

> [!tip]- Solution
> 1. Separate the variables: $-\dfrac{dy}{y^{2}}=dx$.
> 2. Integrate: $\dfrac1y=x+1$.
> 3. Solve for $y$: $y=\dfrac{1}{1+x}$.
> 4. The solution blows up: $\lim_{x\to-1+0}y(x)=+\infty$; it leaves every compact set (Theorem 2.6.3).

## Problem 11.4

Find the complete solution of the Cauchy problem $y'=2xy^{2}$, $y(0)=1$ and its interval of existence.

**Answer:** $y=\dfrac{1}{1-x^{2}}$, $-1<x<1$

> [!tip]- Solution
> 1. Separate the variables: $\dfrac{dy}{y^{2}}=2x\,dx$.
> 2. Integrate: $-\dfrac1y=x^{2}-1$.
> 3. Solve for $y$: $y=\dfrac{1}{1-x^{2}}$.
> 4. The solution blows up: $\lim_{x\to\pm1}y(x)=+\infty$; it leaves every compact set (Theorem 2.6.3).

## Problem 11.5

Find the complete solution of the Cauchy problem $y'=e^{y}$, $y(0)=0$ and its interval of existence.

**Answer:** $y=-\ln(1-x)$, $-\infty<x<1$

> [!tip]- Solution
> 1. Separate the variables: $e^{-y}\,dy=dx$.
> 2. Integrate: $-e^{-y}=x-1$.
> 3. Solve for $y$: $y=-\ln(1-x)$.
> 4. The solution blows up: $\lim_{x\to1-0}y(x)=+\infty$; it leaves every compact set (Theorem 2.6.3).
