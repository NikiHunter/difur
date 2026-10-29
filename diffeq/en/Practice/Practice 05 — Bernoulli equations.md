---
type: practice
id: practice-05
tags: [practice, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Practice 05 — Bernoulli equations

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).
>
> This technique is **not part of the lecture course** — it is an addition for practice.

Theory: [[First-order linear equation]], [[Solving a first-order linear equation]].

The equation $y'+p(x)y=q(x)y^{n}$ ($n\neq0,1$) becomes linear after the substitution $z=y^{1-n}$.

## Problem 5.1

Find the general solution of $y'+\dfrac{y}{x}=xy^{2}\ \ (x>0)$.

**Answer:** $y=\dfrac{1}{Cx-x^{2}}$ and $y\equiv0$

> [!tip]- Solution
> 1. This is a Bernoulli equation; the substitution $z=\dfrac1y$ makes it linear.
> 2. We get $z'-\dfrac{z}{x}=-x$.
> 3. Solve the linear equation: $z=Cx-x^{2}$.
> 4. Back to $y$: $y=\dfrac{1}{Cx-x^{2}}$.
> 5. Dividing may lose solutions; a check shows that $y\equiv0$ is also a solution.

## Problem 5.2

Find the general solution of $y'-y=xy^{2}$.

**Answer:** $y=\dfrac{1}{Ce^{-x}+1-x}$ and $y\equiv0$

> [!tip]- Solution
> 1. This is a Bernoulli equation; the substitution $z=\dfrac1y$ makes it linear.
> 2. We get $z'+z=-x$.
> 3. Solve the linear equation: $z=Ce^{-x}+1-x$.
> 4. Back to $y$: $y=\dfrac{1}{Ce^{-x}+1-x}$.
> 5. Dividing may lose solutions; a check shows that $y\equiv0$ is also a solution.

## Problem 5.3

Find the general solution of $y'+2y=e^{x}y^{2}$.

**Answer:** $y=\dfrac{1}{e^{x}+Ce^{2x}}$ and $y\equiv0$

> [!tip]- Solution
> 1. This is a Bernoulli equation; the substitution $z=\dfrac1y$ makes it linear.
> 2. We get $z'-2z=-e^{x}$.
> 3. Solve the linear equation: $z=Ce^{2x}+e^{x}$.
> 4. Back to $y$: $y=\dfrac{1}{e^{x}+Ce^{2x}}$.
> 5. Dividing may lose solutions; a check shows that $y\equiv0$ is also a solution.

## Problem 5.4

Find the general solution of $y'=\dfrac{y}{x}+\sqrt{y}\ \ (x>0)$.

**Answer:** $y=(x+C\sqrt{x})^{2}$ $(x+C\sqrt x\ge0)$ and $y\equiv0$

> [!tip]- Solution
> 1. This is a Bernoulli equation; the substitution $z=\sqrt{y}$ makes it linear.
> 2. We get $z'-\dfrac{z}{2x}=\dfrac12$.
> 3. Solve the linear equation: $z=x+C\sqrt{x}$.
> 4. Back to $y$: $y=(x+C\sqrt{x})^{2}$.
> 5. Dividing may lose solutions; a check shows that $y\equiv0$ is also a solution.

## Problem 5.5

Find the general solution of $xy'+y=y^{2}\ln x\ \ (x>0)$.

**Answer:** $y=\dfrac{1}{\ln x+1+Cx}$ and $y\equiv0$

> [!tip]- Solution
> 1. This is a Bernoulli equation; the substitution $z=\dfrac1y$ makes it linear.
> 2. We get $z'-\dfrac{z}{x}=-\dfrac{\ln x}{x}$.
> 3. Solve the linear equation: $z=\ln x+1+Cx$.
> 4. Back to $y$: $y=\dfrac{1}{\ln x+1+Cx}$.
> 5. Dividing may lose solutions; a check shows that $y\equiv0$ is also a solution.
