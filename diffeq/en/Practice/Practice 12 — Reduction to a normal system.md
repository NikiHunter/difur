---
type: practice
id: practice-12
tags: [practice, added-by-claude, ode/normal-systems]
added_by: claude
status: checked-with-sympy
---
# Practice 12 — Reduction to a normal system

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Reducing an ODE of order m to a normal system]], [[Normal system]].

## Problem 12.1

Reduce $y'''-xy'+y^{2}=0$ to a normal system.

**Answer:** $\begin{cases}y_1'=y_2\\ y_2'=y_3\\ y_3'=xy_2-y_1^{2}\end{cases}$

> [!tip]- Solution
> 1. Introduce $y_1=y,\ y_2=y',\ y_3=y''$.
> 2. We get the normal system $\begin{cases}y_1'=y_2\\ y_2'=y_3\\ y_3'=xy_2-y_1^{2}\end{cases}$.

## Problem 12.2

Reduce $y''+\sin y=0$ to a normal system.

**Answer:** $\begin{cases}y_1'=y_2\\ y_2'=-\sin y_1\end{cases}$

> [!tip]- Solution
> 1. Introduce $y_1=y,\ y_2=y'$.
> 2. We get the normal system $\begin{cases}y_1'=y_2\\ y_2'=-\sin y_1\end{cases}$.

## Problem 12.3

Reduce $y''+p(x)y'+q(x)y=f(x)$ to a normal system.

**Answer:** $Y'=\begin{pmatrix}0&1\\-q&-p\end{pmatrix}Y+\begin{pmatrix}0\\f\end{pmatrix}$, $Y=\begin{pmatrix}y\\y'\end{pmatrix}$

> [!tip]- Solution
> 1. Introduce $y_1=y,\ y_2=y'$.
> 2. We get the normal system $\begin{cases}y_1'=y_2\\ y_2'=-q(x)y_1-p(x)y_2+f(x)\end{cases}$.
