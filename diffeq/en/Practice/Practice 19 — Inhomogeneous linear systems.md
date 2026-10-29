---
type: practice
id: practice-19
tags: [practice, added-by-claude, ode/linear-systems]
added_by: claude
status: checked-with-sympy
---
# Practice 19 — Inhomogeneous linear systems

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Inhomogeneous linear system]], [[Lagrange's method for linear systems]].

## Problem 19.1

Solve the system $\begin{cases}\dot x=y+1\\ \dot y=-x\end{cases}$.

**Answer:** $X=C_1\begin{pmatrix}\cos t\\-\sin t\end{pmatrix}+C_2\begin{pmatrix}\sin t\\\cos t\end{pmatrix}+\begin{pmatrix}0\\-1\end{pmatrix}$

> [!tip]- Solution
> 1. Look for a constant particular solution from $\mathbb A X+f=0$: $X_p=(0,-1)^{T}$.
> 2. The general solution: $X=C_1\begin{pmatrix}\cos t\\-\sin t\end{pmatrix}+C_2\begin{pmatrix}\sin t\\\cos t\end{pmatrix}+\begin{pmatrix}0\\-1\end{pmatrix}$.

## Problem 19.2

Solve the system $\begin{cases}\dot x=x+y\\ \dot y=y+e^{t}\end{cases}$.

**Answer:** $X=e^{t}\Bigl[\begin{pmatrix}C_1+C_2t\\C_2\end{pmatrix}+\begin{pmatrix}\tfrac{t^{2}}{2}\\t\end{pmatrix}\Bigr]$

> [!tip]- Solution
> 1. Lagrange's method: $\Phi=e^{t}\begin{pmatrix}1&t\\0&1\end{pmatrix},\ \Phi^{-1}f=\begin{pmatrix}-t\\1\end{pmatrix},\ \varphi=\Phi\int\Phi^{-1}f\,dt=e^{t}\begin{pmatrix}\tfrac{t^{2}}{2}\\t\end{pmatrix}$.
> 2. The general solution: $X=e^{t}\Bigl[\begin{pmatrix}C_1+C_2t\\C_2\end{pmatrix}+\begin{pmatrix}\tfrac{t^{2}}{2}\\t\end{pmatrix}\Bigr]$.

## Problem 19.3

Solve the system $\begin{cases}\dot x=y\\ \dot y=-x+2\cos t\end{cases}$.

**Answer:** $X=C_1\begin{pmatrix}\cos t\\-\sin t\end{pmatrix}+C_2\begin{pmatrix}\sin t\\\cos t\end{pmatrix}+\begin{pmatrix}t\sin t\\\sin t+t\cos t\end{pmatrix}$

> [!tip]- Solution
> 1. Lagrange's method: $\varphi=\Phi\int\Phi^{-1}f\,dt,\ \Phi=\begin{pmatrix}\cos t&\sin t\\-\sin t&\cos t\end{pmatrix}$.
> 2. A particular solution: $X_p=(t\sin t,\ \sin t+t\cos t)^{T}$.
> 3. The general solution: $X=C_1\begin{pmatrix}\cos t\\-\sin t\end{pmatrix}+C_2\begin{pmatrix}\sin t\\\cos t\end{pmatrix}+\begin{pmatrix}t\sin t\\\sin t+t\cos t\end{pmatrix}$.

## Problem 19.4

Solve the system $\begin{cases}\dot x=x+2y+2\\ \dot y=2x+y-1\end{cases}$.

**Answer:** $X=C_1e^{3t}\begin{pmatrix}1\\1\end{pmatrix}+C_2e^{-t}\begin{pmatrix}1\\-1\end{pmatrix}+\begin{pmatrix}\tfrac43\\-\tfrac53\end{pmatrix}$

> [!tip]- Solution
> 1. Look for a constant particular solution from $\mathbb A X+f=0$: $X_p=\Bigl(\tfrac43,-\tfrac53\Bigr)^{T}$.
> 2. The general solution: $X=C_1e^{3t}\begin{pmatrix}1\\1\end{pmatrix}+C_2e^{-t}\begin{pmatrix}1\\-1\end{pmatrix}+\begin{pmatrix}\tfrac43\\-\tfrac53\end{pmatrix}$.
