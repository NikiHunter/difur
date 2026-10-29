---
type: practice
id: practice-03
tags: [practice, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Practice 03 — Homogeneous equations

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).
>
> This technique is **not part of the lecture course** — it is an addition for practice.

Theory: [[Separable equation]], [[Separation of variables]].

An equation of the form $y'=f(y/x)$ is called homogeneous. The substitution $y=ux$ turns such an equation into a separable equation for $u(x)$.

## Problem 3.1

Find the general integral of $y'=\dfrac{y}{x}+\dfrac{x}{y}\ \ (x>0)$.

**Answer:** $y^{2}=2x^{2}(\ln x+C)$

> [!tip]- Solution
> 1. Substitute: $y=ux,\ y'=u+xu'$.
> 2. We get $xu'=\dfrac1u$.
> 3. Separate the variables: $u\,du=\dfrac{dx}{x}$.
> 4. Integrate: $\dfrac{u^{2}}{2}=\ln x+C$.
> 5. Back to $y$: $y^{2}=2x^{2}(\ln x+C)$.

## Problem 3.2

Find the general solution of $(x+y)\,dx-x\,dy=0\ \ (x>0)$.

**Answer:** $y=x(\ln x+C)$

> [!tip]- Solution
> 1. Substitute: $y=ux,\ y'=u+xu'$.
> 2. We get $u+xu'=1+u,\ xu'=1$.
> 3. Integrate: $u=\ln x+C$.
> 4. Back to $y$: $y=x(\ln x+C)$.

## Problem 3.3

Find the general solution of $y'=\dfrac{y^{2}+xy}{x^{2}}\ \ (x>0)$.

**Answer:** $y=-\dfrac{x}{\ln x+C}$ and $y\equiv0$

> [!tip]- Solution
> 1. Substitute: $y=ux,\ y'=u+xu'$.
> 2. We get $xu'=u^{2}$.
> 3. Separate the variables: $\dfrac{du}{u^{2}}=\dfrac{dx}{x}\quad(u\neq0)$.
> 4. Integrate: $-\dfrac1u=\ln x+C$.
> 5. Back to $y$: $y=-\dfrac{x}{\ln x+C}$.
> 6. Dividing may lose solutions; a check shows that $y\equiv0$ is also a solution.

## Problem 3.4

Find the general integral of $y'=\dfrac{x-y}{x+y}$.

**Answer:** $x^{2}-2xy-y^{2}=C$

> [!tip]- Solution
> 1. Substitute: $y=ux,\ y'=u+xu'$.
> 2. We get $xu'=\dfrac{1-2u-u^{2}}{1+u}$.
> 3. Separate the variables: $\dfrac{(1+u)\,du}{1-2u-u^{2}}=\dfrac{dx}{x}$.
> 4. Integrate: $-\tfrac12\ln|1-2u-u^{2}|=\ln|x|+C_1$.
> 5. Back to $y$: $x^{2}-2xy-y^{2}=C$.
>
> The same equation can be written as the exact equation $(y-x)\,dx+(x+y)\,dy=0$.

## Problem 3.5

Find the general solution of $y'=e^{y/x}+\dfrac{y}{x}\ \ (x>0)$.

**Answer:** $y=-x\ln(C-\ln x)$, $\ln x<C$

> [!tip]- Solution
> 1. Substitute: $y=ux,\ y'=u+xu'$.
> 2. We get $xu'=e^{u}$.
> 3. Separate the variables: $e^{-u}\,du=\dfrac{dx}{x}$.
> 4. Integrate: $-e^{-u}=\ln x-C$.
> 5. Back to $y$: $y=-x\ln(C-\ln x)$.
