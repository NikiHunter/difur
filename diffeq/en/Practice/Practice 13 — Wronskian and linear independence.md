---
type: practice
id: practice-13
tags: [practice, added-by-claude, ode/linear-homogeneous]
added_by: claude
status: checked-with-sympy
---
# Practice 13 — Wronskian and linear independence

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Wronskian]], [[Fundamental system of solutions]].

## Problem 13.1

Compute the Wronskian of $e^{x},\ e^{2x}$. Are the functions linearly independent?

**Answer:** $W=e^{3x}\neq0$: independent.

> [!tip]- Solution
> 1. The Wronskian: $W=\begin{vmatrix}e^{x}&e^{2x}\\e^{x}&2e^{2x}\end{vmatrix}=e^{3x}$.
> 2. Since $W\neq0$, the functions are linearly independent.

## Problem 13.2

Compute the Wronskian of $1,\ x,\ x^{2}$. Are the functions linearly independent?

**Answer:** $W=2$: independent.

> [!tip]- Solution
> 1. The Wronskian: $W=\begin{vmatrix}1&x&x^{2}\\0&1&2x\\0&0&2\end{vmatrix}=2$.
> 2. Since $W=2\neq0$, the functions are linearly independent.

## Problem 13.3

Compute the Wronskian of $\sin x,\ \cos x$. Are the functions linearly independent?

**Answer:** $W=-1$: independent.

> [!tip]- Solution
> 1. The Wronskian: $W=\begin{vmatrix}\sin x&\cos x\\\cos x&-\sin x\end{vmatrix}=-1$.
> 2. Since $W\neq0$, the functions are linearly independent.

## Problem 13.4

Compute the Wronskian of $x,\ |x|$. Are the functions linearly independent?

**Answer:** $W\equiv0$ for $x\neq0$, yet the functions are independent on $\mathbb R$.

> [!tip]- Solution
> 1. The Wronskian: $W=x\,\mathrm{sgn}\,x-|x|=0\ \ (x\neq0)$.
> 2. But the functions are independent on $\mathbb R$: $c_1x+c_2|x|\equiv0\Rightarrow c_1=c_2=0$ (substitute $x=\pm1$).
> 3. There is no contradiction with Theorem 3.2.2: $x,\ |x|$ are not solutions of one HLDE-2 on $\mathbb R$.

## Problem 13.5

Compute the Wronskian of $e^{x},\ xe^{x}$. Are the functions linearly independent?

**Answer:** $W=e^{2x}\neq0$: independent.

> [!tip]- Solution
> 1. The Wronskian: $W=\begin{vmatrix}e^{x}&xe^{x}\\e^{x}&(x+1)e^{x}\end{vmatrix}=e^{2x}$.
> 2. Since $W\neq0$, the functions are linearly independent.
