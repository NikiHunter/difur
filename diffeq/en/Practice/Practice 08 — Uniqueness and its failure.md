---
type: practice
id: practice-08
tags: [practice, added-by-claude, ode/first-order]
added_by: claude
status: checked-with-sympy
---
# Practice 08 — Uniqueness and its failure

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Uniqueness point]], [[Uniqueness theorem for first-order ODEs]], [[Singular solution]].

## Problem 8.1

Show that the Cauchy problem $y'=3y^{2/3}$, $y(0)=0$ has infinitely many solutions. Why does the uniqueness theorem not apply?

**Answer:** For example, $y\equiv0$ and $y=x^{3}$; in general $y=0$ for $x<c$ and $y=(x-c)^{3}$ for $x\ge c$ ($c\ge0$). The derivative $f_y=2y^{-1/3}$ is unbounded near $y=0$.

> [!tip]- Solution
> 1. Check by substitution: $y=x^{3}:\ y'=3x^{2}=3\,(x^{3})^{2/3}$.
> 2. Gluing with zero gives the solutions $y_c=\begin{cases}0,&x<c\\(x-c)^{3},&x\ge c\end{cases}$ for every $c\ge0$.
> 3. The hypothesis of the uniqueness theorem fails: $\dfrac{\partial f}{\partial y}=2y^{-1/3}\to\infty\ \ (y\to0)$.

## Problem 8.2

Find the points of non-uniqueness of $y'=x\sqrt{y}$ ($y\ge0$).

**Answer:** Both $y\equiv0$ and $y=\dfrac{(x^{2}-x_0^{2})^{2}}{16}$ for $x^{2}\ge x_0^{2}$ pass through $(x_0,0)$: points of the $x$-axis are not uniqueness points; for $y>0$ uniqueness holds.

> [!tip]- Solution
> 1. Check by substitution: $y=\dfrac{x^{4}}{16}:\ y'=\dfrac{x^{3}}{4}=x\sqrt{\dfrac{x^{4}}{16}}$.
> 2. The hypothesis of the uniqueness theorem fails: $\dfrac{\partial f}{\partial y}=\dfrac{x}{2\sqrt y}\to\infty\ \ (y\to0+,\ x\neq0)$.

## Problem 8.3

Prove that the Cauchy problem $y'=\sin(xy)$, $y(0)=0$ has only the solution $y\equiv0$.

**Answer:** $y\equiv0$ is the only solution.

> [!tip]- Solution
> 1. The hypotheses of the uniqueness theorem hold in the whole plane: $f=\sin(xy),\ \dfrac{\partial f}{\partial y}=x\cos(xy)\in C(\mathbb{R}^{2})$.
> 2. Check by substitution: $y\equiv0:\ 0=\sin0$.

## Problem 8.4

Solve $y'=\sqrt{1-y^{2}}$ and find all points of non-uniqueness.

**Answer:** The solutions are $y=\sin(x+C)$ (where $\cos(x+C)\ge0$) and $y\equiv\pm1$; uniqueness fails exactly at the points with $|y|=1$.

> [!tip]- Solution
> 1. Separate the variables: $\dfrac{dy}{\sqrt{1-y^{2}}}=dx\quad(|y|<1)$.
> 2. Integrate: $\arcsin y=x+C$.
> 3. Singular solutions: $y\equiv\pm1$; the curves $y=\sin(x+C)$ touch them.
