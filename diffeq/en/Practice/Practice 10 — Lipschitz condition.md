---
type: practice
id: practice-10
tags: [practice, added-by-claude, ode/lipschitz]
added_by: claude
status: checked-with-sympy
---
# Practice 10 — Lipschitz condition

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Lipschitz condition]], [[Criterion of local Lipschitz continuity]].

## Problem 10.1

Find a Lipschitz constant in $y$ for $f(x,y)=x^{2}+y^{2}$ on the rectangle $|x|\le1$, $|y|\le2$.

**Answer:** $L=4$

> [!tip]- Solution
> 1. The partial derivative: $\dfrac{\partial f}{\partial y}=2y$.
> 2. The set is convex, so by the corollary of Theorem 2.3.1 $L=\max_{|y|\le2}|2y|=4$.

## Problem 10.2

Does $f(x,y)=\sqrt{|y|}$ satisfy the local Lipschitz condition in $y$ on the whole plane?

**Answer:** No: in every neighbourhood of a point $(x_0,0)$ the Lipschitz condition in $y$ fails.

> [!tip]- Solution
> 1. The ratio $\dfrac{|f(x,y)-f(x,0)|}{|y|}=\dfrac{1}{\sqrt{|y|}}\to\infty\ \ (y\to0)$, so there is no common constant $L$ in any neighbourhood of the points $(x,0)$.

## Problem 10.3

Find a Lipschitz constant in $y$ for $f(x,y)=x\sin y$ in the strip $|x|\le3$.

**Answer:** $L=3$

> [!tip]- Solution
> 1. The partial derivative: $\dfrac{\partial f}{\partial y}=x\cos y$.
> 2. The set is convex, so by the corollary of Theorem 2.3.1 $|x\cos y|\le3$.

## Problem 10.4

Does $f(x,y)=\dfrac{y}{1+x^{2}}$ satisfy the Lipschitz condition in $y$ on the whole plane? With which constant?

**Answer:** Yes, globally with $L=1$.

> [!tip]- Solution
> 1. The partial derivative: $\dfrac{\partial f}{\partial y}=\dfrac{1}{1+x^{2}}$.
> 2. The set is convex, so by the corollary of Theorem 2.3.1 $L=\sup_{\mathbb{R}^{2}}\dfrac{1}{1+x^{2}}=1$.
