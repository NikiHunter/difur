---
type: practice
id: practice-02
tags: [practice, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Practice 02 — Separable equations

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Separable equation]], [[Separation of variables]].

## Problem 2.1

Find the general solution of $y'=2xy$.

**Answer:** $y=Ce^{x^{2}}$, $C\in\mathbb{R}$

> [!tip]- Solution
> 1. Separate the variables: $\dfrac{dy}{y}=2x\,dx\quad(y\neq0)$.
> 2. Integrate: $\ln|y|=x^{2}+C_1$.
> 3. Solve for $y$: $y=Ce^{x^{2}},\ C\neq0$.
> 4. The solution $y\equiv0$ lost in the division is included in the answer with $C=0$.

## Problem 2.2

Solve the Cauchy problem $y'=y^{2}\cos x$, $y(0)=1$.

**Answer:** $y=\dfrac{1}{1-\sin x}$, $-\dfrac{3\pi}{2}<x<\dfrac{\pi}{2}$

> [!tip]- Solution
> 1. Separate the variables: $\dfrac{dy}{y^{2}}=\cos x\,dx$.
> 2. Integrate: $-\dfrac1y=\sin x+C$.
> 3. From the initial condition: $-1=0+C,\ C=-1$.
> 4. Solve for $y$: $y=\dfrac{1}{1-\sin x}$.
> 5. The solution is defined for $-\dfrac{3\pi}{2}<x<\dfrac{\pi}{2}$ (the maximal interval containing the initial point).

## Problem 2.3

Find the general solution of $y'=\dfrac{y\ln y}{x}\ \ (x>0,\ y>0)$.

**Answer:** $y=e^{Cx}$, $C\in\mathbb{R}$

> [!tip]- Solution
> 1. Separate the variables: $\dfrac{dy}{y\ln y}=\dfrac{dx}{x}\quad(y\neq1)$.
> 2. Integrate: $\ln|\ln y|=\ln x+C_1$.
> 3. Solve for $y$: $\ln y=Cx,\ y=e^{Cx},\ C\neq0$.
> 4. The solution $y\equiv1$ lost in the division is included in the answer with $C=0$.

## Problem 2.4

Find the general solution of $(1+x^{2})\,dy-2xy\,dx=0$.

**Answer:** $y=C(1+x^{2})$, $C\in\mathbb{R}$

> [!tip]- Solution
> 1. Separate the variables: $\dfrac{dy}{y}=\dfrac{2x\,dx}{1+x^{2}}\quad(y\neq0)$.
> 2. Integrate: $\ln|y|=\ln(1+x^{2})+C_1$.
> 3. Solve for $y$: $y=C(1+x^{2}),\ C\neq0$.
> 4. The solution $y\equiv0$ lost in the division is included in the answer with $C=0$.

## Problem 2.5

Solve the Cauchy problem $y'=e^{x-y}$, $y(0)=0$.

**Answer:** $y=x$

> [!tip]- Solution
> 1. Separate the variables: $e^{y}\,dy=e^{x}\,dx$.
> 2. Integrate: $e^{y}=e^{x}+C$.
> 3. From the initial condition: $1=1+C,\ C=0$.
> 4. Solve for $y$: $y=x$.

## Problem 2.6

Solve the Cauchy problem $y'=\dfrac{1+y^{2}}{1+x^{2}}$, $y(0)=1$.

**Answer:** $y=\dfrac{1+x}{1-x}$, $x<1$

> [!tip]- Solution
> 1. Separate the variables: $\dfrac{dy}{1+y^{2}}=\dfrac{dx}{1+x^{2}}$.
> 2. Integrate: $\arctan y=\arctan x+C$.
> 3. From the initial condition: $C=\dfrac{\pi}{4}$.
> 4. Solve for $y$: $y=\tan\Bigl(\arctan x+\dfrac{\pi}{4}\Bigr)=\dfrac{1+x}{1-x}$.
> 5. The solution is defined for $x<1$ (the maximal interval containing the initial point).

## Problem 2.7

Find the general integral of $xyy'=1-x^{2}$.

**Answer:** $x^{2}+y^{2}-2\ln|x|=C$

> [!tip]- Solution
> 1. Separate the variables: $y\,dy=\Bigl(\dfrac1x-x\Bigr)dx$.
> 2. Integrate: $\dfrac{y^{2}}{2}=\ln|x|-\dfrac{x^{2}}{2}+C_1$.
> 3. We get $x^{2}+y^{2}-2\ln|x|=C$.

## Problem 2.8

Solve the Cauchy problem $y'=y(1-y)$, $y(0)=\tfrac12$.

**Answer:** $y=\dfrac{1}{1+e^{-x}}$

> [!tip]- Solution
> 1. Separate the variables: $\dfrac{dy}{y(1-y)}=dx\quad(y\neq0,1)$.
> 2. Integrate: $\ln\Bigl|\dfrac{y}{1-y}\Bigr|=x+C_1$.
> 3. From the initial condition: $\dfrac{y}{1-y}=e^{x}$.
> 4. Solve for $y$: $y=\dfrac{1}{1+e^{-x}}$.
> 5. Dividing may lose solutions; a check shows that $y\equiv0,\ y\equiv1$ is also a solution.
