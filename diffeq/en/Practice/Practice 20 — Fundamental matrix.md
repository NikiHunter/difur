---
type: practice
id: practice-20
tags: [practice, added-by-claude, ode/linear-systems]
added_by: claude
status: checked-with-sympy
---
# Practice 20 — Fundamental matrix

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Fundamental matrix]], [[Theorem on the general form of a fundamental matrix]].

## Problem 20.1

Check that $\Phi(t)=\begin{pmatrix}1&t\\0&1\end{pmatrix}$ is a fundamental matrix of the system $\dot x=y$, $\dot y=0$.

**Answer:** $\Phi(t)=\begin{pmatrix}1&t\\0&1\end{pmatrix}$

> [!tip]- Solution
> 1. Check: $\Phi'=\begin{pmatrix}0&1\\0&0\end{pmatrix}=\mathbb{A}\Phi$.
> 2. The determinant is $\det\Phi=1\neq0$, so the matrix is fundamental.

## Problem 20.2

The matrix $\Phi(t)=\begin{pmatrix}e^{t}&e^{2t}\\e^{t}&2e^{2t}\end{pmatrix}$ is fundamental for some system $\dot X=\mathbb{A}X$ with a constant $\mathbb{A}$. Find $\mathbb{A}$.

**Answer:** $\mathbb{A}=\begin{pmatrix}0&1\\-2&3\end{pmatrix}$, $\dot x=y$, $\dot y=-2x+3y$

> [!tip]- Solution
> 1. The determinant is $\det\Phi=e^{3t}\neq0$, so the matrix is fundamental.
> 2. By Theorem 4.2.6 $\Phi'=\mathbb A\Phi$, hence $\mathbb{A}=\Phi'\Phi^{-1}=\begin{pmatrix}0&1\\-2&3\end{pmatrix}$.

## Problem 20.3

Solve the Cauchy problem for the system $\begin{cases}\dot x=x+2y\\ \dot y=2x+y\end{cases}$, $x(0)=1,\ y(0)=3$.

**Answer:** $x=2e^{3t}-e^{-t}$, $y=2e^{3t}+e^{-t}$

> [!tip]- Solution
> 1. $\Phi(t)=\begin{pmatrix}e^{3t}&e^{-t}\\e^{3t}&-e^{-t}\end{pmatrix},\ \Phi(0)^{-1}\begin{pmatrix}1\\3\end{pmatrix}=\begin{pmatrix}2\\-1\end{pmatrix}$.
> 2. The solution of the Cauchy problem: $X=\Phi(t)\Phi(0)^{-1}X_0=2e^{3t}\begin{pmatrix}1\\1\end{pmatrix}-e^{-t}\begin{pmatrix}1\\-1\end{pmatrix}$.
