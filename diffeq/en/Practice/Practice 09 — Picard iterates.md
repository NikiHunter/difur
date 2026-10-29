---
type: practice
id: practice-09
tags: [practice, added-by-claude, ode/picard]
added_by: claude
status: checked-with-sympy
---
# Practice 09 — Picard iterates

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Picard iterates]], [[Picard's theorem]].

## Problem 9.1

Construct the Picard iterates for the Cauchy problem $y'=y$, $y(0)=1$ and find their limit.

**Answer:** $\varphi_n=\sum_{k=0}^{n}\dfrac{x^{k}}{k!}\to e^{x}$

> [!tip]- Solution
> 1. $\varphi_0=1,\ \varphi_1=1+\int_0^x1\,ds=1+x,\ \varphi_2=1+x+\dfrac{x^{2}}{2}$.
> 2. By induction, $\varphi_n=\sum_{k=0}^{n}\dfrac{x^{k}}{k!}\to e^{x}$.

## Problem 9.2

Construct the Picard iterates for the Cauchy problem $y'=x+y$, $y(0)=0$ and find their limit.

**Answer:** $\varphi_n=\sum_{k=2}^{n+1}\dfrac{x^{k}}{k!}\to e^{x}-x-1$

> [!tip]- Solution
> 1. $\varphi_0=0,\ \varphi_1=\dfrac{x^{2}}{2},\ \varphi_2=\dfrac{x^{2}}{2}+\dfrac{x^{3}}{6},\ \varphi_3=\dfrac{x^{2}}{2}+\dfrac{x^{3}}{6}+\dfrac{x^{4}}{24}$.
> 2. By induction, $\varphi_n\to e^{x}-x-1$.

## Problem 9.3

Construct the Picard iterates for the Cauchy problem $y'=2xy$, $y(0)=1$ and find their limit.

**Answer:** $\varphi_n=\sum_{k=0}^{n}\dfrac{x^{2k}}{k!}\to e^{x^{2}}$

> [!tip]- Solution
> 1. $\varphi_0=1,\ \varphi_1=1+x^{2},\ \varphi_2=1+x^{2}+\dfrac{x^{4}}{2}$.
> 2. By induction, $\varphi_n\to e^{x^{2}}$.

## Problem 9.4

Construct the Picard iterates for the Cauchy problem $y'=y^{2}$, $y(0)=1$ and find their limit.

**Answer:** $\varphi_1=1+x$, $\varphi_2=1+x+x^{2}+\dfrac{x^{3}}{3}$; the limit is $\dfrac{1}{1-x}$ for $|x|<1$

> [!tip]- Solution
> 1. $\varphi_1=1+\int_0^x1\,ds=1+x,\ \varphi_2=1+\int_0^x(1+s)^{2}ds=1+x+x^{2}+\dfrac{x^{3}}{3}$.
> 2. The exact solution is $y=\dfrac{1}{1-x}=1+x+x^{2}+x^{3}+\dots$; $\varphi_2$ agrees with its Taylor series up to $x^{2}$.
