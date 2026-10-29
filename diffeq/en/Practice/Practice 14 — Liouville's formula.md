---
type: practice
id: practice-14
tags: [practice, added-by-claude, ode/liouville]
added_by: claude
status: checked-with-sympy
---
# Practice 14 — Liouville's formula

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Ostrogradsky–Liouville formula]], [[Wronskian]].

## Problem 14.1

Find the Wronskian of solutions of $x^{2}y''+xy'-y=0$ ($x>0$) by Liouville's formula and compare with the FSS $x$, $\dfrac1x$.

**Answer:** $W=\dfrac{C}{x}$; for $x$, $\dfrac1x$ one gets $C=-2$.

> [!tip]- Solution
> 1. Divide by the leading coefficient: $y''+\dfrac1x\,y'-\dfrac{1}{x^{2}}\,y=0,\ p_1=\dfrac1x$.
> 2. By Liouville's formula: $W(x)=W(x_0)e^{-\int_{x_0}^{x}ds/s}=\dfrac{C}{x}$.
> 3. The Wronskian: $W\Bigl(x,\dfrac1x\Bigr)=-\dfrac{2}{x}$.

## Problem 14.2

The equation $y''-\dfrac{2}{x}y'+\dfrac{2}{x^{2}}y=0$ ($x>0$) has the solution $y_1=x$. Find a second solution and the general solution.

**Answer:** $y=C_1x+C_2x^{2}$

> [!tip]- Solution
> 1. By Liouville's formula: $W=Ce^{\int2\,dx/x}=Cx^{2}$.
> 2. Since $W=y_1y_2'-y_1'y_2=y_1^{2}(y_2/y_1)'$, we have $\Bigl(\dfrac{y_2}{x}\Bigr)'=C,\ y_2=x^{2}$.
> 3. The general solution: $y=C_1x+C_2x^{2}$.

## Problem 14.3

For the system $\dot X=\mathbb{A}X$, $\mathbb{A}=\begin{pmatrix}1&2\\3&4\end{pmatrix}$, find $\det\Phi(t)$ for a fundamental matrix $\Phi$ without solving the system.

**Answer:** $\det\Phi(t)=\det\Phi(0)\,e^{5t}$

> [!tip]- Solution
> 1. The trace of the matrix: $\operatorname{Sp}\mathbb{A}=1+4=5$.
> 2. By Liouville's formula: $\det\Phi(t)=\det\Phi(0)\,e^{5t}$.
