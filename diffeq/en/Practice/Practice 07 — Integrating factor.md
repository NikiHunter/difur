---
type: practice
id: practice-07
tags: [practice, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Practice 07 — Integrating factor

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Integrating factor]], [[Theorem on existence of an integrating factor]].

## Problem 7.1

Find the general solution of $(x^{2}+y)\,dx-x\,dy=0\ \ (x\neq0)$.

**Answer:** $y=x^{2}-Cx$

> [!tip]- Solution
> 1. The expression $\dfrac{m_y-n_x}{n}=\dfrac{1-(-1)}{-x}=-\dfrac{2}{x}$ depends only on $x$, so there is a factor $\mu(x)$ with $\mu'/\mu$ equal to it.
> 2. The integrating factor: $\mu=e^{-\int 2\,dx/x}=\dfrac{1}{x^{2}}$.
> 3. Find $u$ with $u_x=\mu m$, $u_y=\mu n$: $u=x-\dfrac{y}{x}$.
> 4. The general integral: $x-\dfrac{y}{x}=C\iff y=x^{2}-Cx$.

## Problem 7.2

Find the general integral of $(y+xy^{2})\,dx-x\,dy=0$.

**Answer:** $\dfrac{x}{y}+\dfrac{x^{2}}{2}=C$ and $y\equiv0$

> [!tip]- Solution
> 1. The expression $\dfrac{n_x-m_y}{m}=\dfrac{-1-1-2xy}{y(1+xy)}=-\dfrac{2}{y}$ depends only on $y$, so there is a factor $\mu(y)$ with $\mu'/\mu$ equal to it.
> 2. The integrating factor: $\mu=\dfrac{1}{y^{2}}$.
> 3. Find $u$ with $u_x=\mu m$, $u_y=\mu n$: $u=\dfrac{x}{y}+\dfrac{x^{2}}{2}$.
> 4. The general integral: $\dfrac{x}{y}+\dfrac{x^{2}}{2}=C$.
> 5. Dividing may lose solutions; a check shows that $y\equiv0$ is also a solution.

## Problem 7.3

Find the general integral of $(2xy+2y^{2}+y)\,dx+(x+2y)\,dy=0$.

**Answer:** $e^{2x}(xy+y^{2})=C$

> [!tip]- Solution
> 1. The expression $\dfrac{m_y-n_x}{n}=\dfrac{2x+4y+1-1}{x+2y}=2$ depends only on $x$, so there is a factor $\mu(x)$ with $\mu'/\mu$ equal to it.
> 2. The integrating factor: $\mu=e^{2x}$.
> 3. Find $u$ with $u_x=\mu m$, $u_y=\mu n$: $u=e^{2x}(xy+y^{2})$.
> 4. The general integral: $e^{2x}(xy+y^{2})=C$.

## Problem 7.4

Find the general integral of $y\,dx+(2x+3y)\,dy=0$.

**Answer:** $xy^{2}+y^{3}=C$

> [!tip]- Solution
> 1. The expression $\dfrac{n_x-m_y}{m}=\dfrac{2-1}{y}=\dfrac1y$ depends only on $y$, so there is a factor $\mu(y)$ with $\mu'/\mu$ equal to it.
> 2. The integrating factor: $\mu=y$.
> 3. Find $u$ with $u_x=\mu m$, $u_y=\mu n$: $u=xy^{2}+y^{3}$.
> 4. The general integral: $xy^{2}+y^{3}=C$.

## Problem 7.5

Find the general integral of $(x^{2}+y^{2}+x)\,dx+y\,dy=0$.

**Answer:** $e^{2x}(x^{2}+y^{2})=C$

> [!tip]- Solution
> 1. The expression $\dfrac{m_y-n_x}{n}=\dfrac{2y}{y}=2$ depends only on $x$, so there is a factor $\mu(x)$ with $\mu'/\mu$ equal to it.
> 2. The integrating factor: $\mu=e^{2x}$.
> 3. Find $u$ with $u_x=\mu m$, $u_y=\mu n$: $u=\tfrac12e^{2x}(x^{2}+y^{2})$.
> 4. The general integral: $e^{2x}(x^{2}+y^{2})=C$.
