---
type: practice
id: practice-06
tags: [practice, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Practice 06 — Exact equations

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Exact equation]], [[Criterion for an exact equation]], [[Solving an exact equation]].

## Problem 6.1

Find the general integral of $(2x+y)\,dx+(x+2y)\,dy=0$.

**Answer:** $x^{2}+xy+y^{2}=C$

> [!tip]- Solution
> 1. Check the criterion: $\dfrac{\partial m}{\partial y}=1=\dfrac{\partial n}{\partial x}$, so the equation is exact.
> 2. Find $u$ with $u_x=m$, $u_y=n$: $u=x^{2}+xy+y^{2}$.
> 3. The general integral: $x^{2}+xy+y^{2}=C$.

## Problem 6.2

Find the general integral of $(3x^{2}+6xy^{2})\,dx+(6x^{2}y+4y^{3})\,dy=0$.

**Answer:** $x^{3}+3x^{2}y^{2}+y^{4}=C$

> [!tip]- Solution
> 1. Check the criterion: $m_y=12xy=n_x$, so the equation is exact.
> 2. Find $u$ with $u_x=m$, $u_y=n$: $u=x^{3}+3x^{2}y^{2}+y^{4}$.
> 3. The general integral: $x^{3}+3x^{2}y^{2}+y^{4}=C$.

## Problem 6.3

Find the general integral of $(e^{x}\sin y+2x)\,dx+(e^{x}\cos y-1)\,dy=0$.

**Answer:** $e^{x}\sin y+x^{2}-y=C$

> [!tip]- Solution
> 1. Check the criterion: $m_y=e^{x}\cos y=n_x$, so the equation is exact.
> 2. Find $u$ with $u_x=m$, $u_y=n$: $u=e^{x}\sin y+x^{2}-y$.
> 3. The general integral: $e^{x}\sin y+x^{2}-y=C$.

## Problem 6.4

Find the general integral of $(y\cos x+2xe^{y})\,dx+(\sin x+x^{2}e^{y}-1)\,dy=0$.

**Answer:** $y\sin x+x^{2}e^{y}-y=C$

> [!tip]- Solution
> 1. Check the criterion: $m_y=\cos x+2xe^{y}=n_x$, so the equation is exact.
> 2. Find $u$ with $u_x=m$, $u_y=n$: $u=y\sin x+x^{2}e^{y}-y$.
> 3. The general integral: $y\sin x+x^{2}e^{y}-y=C$.

## Problem 6.5

Find the integral curve of $(2xy-\sin x)\,dx+(x^{2}-2y)\,dy=0$ with $y(0)=1$.

**Answer:** $x^{2}y+\cos x-y^{2}=0$

> [!tip]- Solution
> 1. Check the criterion: $m_y=2x=n_x$, so the equation is exact.
> 2. Find $u$ with $u_x=m$, $u_y=n$: $u=x^{2}y+\cos x-y^{2}$.
> 3. From the initial condition: $u(0,1)=0+1-1=0$.
> 4. The general integral: $x^{2}y+\cos x-y^{2}=0$.

## Problem 6.6

Find the general integral of $(\ln y+2x)\,dx+\Bigl(\dfrac{x}{y}-1\Bigr)dy=0\ \ (y>0)$.

**Answer:** $x\ln y+x^{2}-y=C$

> [!tip]- Solution
> 1. Check the criterion: $m_y=\dfrac1y=n_x$, so the equation is exact.
> 2. Find $u$ with $u_x=m$, $u_y=n$: $u=x\ln y+x^{2}-y$.
> 3. The general integral: $x\ln y+x^{2}-y=C$.
