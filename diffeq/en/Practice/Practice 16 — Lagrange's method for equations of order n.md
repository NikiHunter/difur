---
type: practice
id: practice-16
tags: [practice, added-by-claude, ode/linear-inhomogeneous]
added_by: claude
status: checked-with-sympy
---
# Practice 16 — Lagrange's method for equations of order n

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Lagrange's method]], [[Inhomogeneous linear equation of order n]].

## Problem 16.1

Find the general solution of $y''+y=\dfrac{1}{\cos x}\ \ \bigl(|x|<\tfrac{\pi}{2}\bigr)$ by Lagrange's method.

**Answer:** $y=C_1\cos x+C_2\sin x+\cos x\ln\cos x+x\sin x$

> [!tip]- Solution
> 1. An FSS of the homogeneous equation: $y_1=\cos x,\ y_2=\sin x$.
> 2. Lagrange's system: $\begin{cases}C_1'\cos x+C_2'\sin x=0\\ -C_1'\sin x+C_2'\cos x=\dfrac{1}{\cos x}\end{cases}$.
> 3. Solve it: $C_1'=-\tan x,\ C_2'=1$.
> 4. Integrate: $C_1=\ln\cos x+\tilde C_1,\ C_2=x+\tilde C_2$.
> 5. The general solution: $y=\tilde C_1\cos x+\tilde C_2\sin x+\cos x\ln\cos x+x\sin x$.

## Problem 16.2

Find the general solution of $y''-2y'+y=\dfrac{e^{x}}{x}\ \ (x>0)$ by Lagrange's method.

**Answer:** $y=e^{x}(C_1+C_2x+x\ln x)$

> [!tip]- Solution
> 1. An FSS of the homogeneous equation: $y_1=e^{x},\ y_2=xe^{x}$.
> 2. Lagrange's system: $\begin{cases}C_1'e^{x}+C_2'xe^{x}=0\\ C_1'e^{x}+C_2'(1+x)e^{x}=\dfrac{e^{x}}{x}\end{cases}$.
> 3. Solve it: $C_2'=\dfrac1x,\ C_1'=-1$.
> 4. Integrate: $C_1=-x+\tilde C_1,\ C_2=\ln x+\tilde C_2$.
> 5. The general solution: $y=e^{x}(\tilde C_1+(\tilde C_2-1)x+x\ln x)$.

## Problem 16.3

Find the general solution of $y''+y=\tan x\ \ \bigl(|x|<\tfrac{\pi}{2}\bigr)$ by Lagrange's method.

**Answer:** $y=C_1\cos x+C_2\sin x-\cos x\ln\dfrac{1+\sin x}{\cos x}$

> [!tip]- Solution
> 1. An FSS of the homogeneous equation: $y_1=\cos x,\ y_2=\sin x$.
> 2. Lagrange's system: $\begin{cases}C_1'\cos x+C_2'\sin x=0\\ -C_1'\sin x+C_2'\cos x=\tan x\end{cases}$.
> 3. Solve it: $C_1'=\cos x-\dfrac{1}{\cos x},\ C_2'=\sin x$.
> 4. Integrate: $C_1=\sin x-\ln\dfrac{1+\sin x}{\cos x}+\tilde C_1,\ C_2=-\cos x+\tilde C_2$.
> 5. The general solution: $y=\tilde C_1\cos x+\tilde C_2\sin x-\cos x\ln\dfrac{1+\sin x}{\cos x}$.

## Problem 16.4

Find the general solution of $y''+4y=\dfrac{1}{\sin2x}\ \ \bigl(0<x<\tfrac{\pi}{2}\bigr)$ by Lagrange's method.

**Answer:** $y=C_1\cos2x+C_2\sin2x-\dfrac{x}{2}\cos2x+\dfrac14\sin2x\ln\sin2x$

> [!tip]- Solution
> 1. An FSS of the homogeneous equation: $y_1=\cos2x,\ y_2=\sin2x,\ W=2$.
> 2. Lagrange's system: $\begin{cases}C_1'\cos2x+C_2'\sin2x=0\\ -2C_1'\sin2x+2C_2'\cos2x=\dfrac{1}{\sin2x}\end{cases}$.
> 3. Solve it: $C_1'=-\dfrac12,\ C_2'=\dfrac{\cos2x}{2\sin2x}$.
> 4. Integrate: $C_1=-\dfrac{x}{2}+\tilde C_1,\ C_2=\dfrac14\ln\sin2x+\tilde C_2$.
> 5. The general solution: $y=\tilde C_1\cos2x+\tilde C_2\sin2x-\dfrac{x}{2}\cos2x+\dfrac14\sin2x\ln\sin2x$.

## Problem 16.5

Find the general solution of $y''+y=\dfrac{1}{\sin x}\ \ (0<x<\pi)$ by Lagrange's method.

**Answer:** $y=C_1\cos x+C_2\sin x-x\cos x+\sin x\ln\sin x$

> [!tip]- Solution
> 1. An FSS of the homogeneous equation: $y_1=\cos x,\ y_2=\sin x$.
> 2. Lagrange's system: $\begin{cases}C_1'\cos x+C_2'\sin x=0\\ -C_1'\sin x+C_2'\cos x=\dfrac{1}{\sin x}\end{cases}$.
> 3. Solve it: $C_1'=-1,\ C_2'=\dfrac{\cos x}{\sin x}$.
> 4. Integrate: $C_1=-x+\tilde C_1,\ C_2=\ln\sin x+\tilde C_2$.
> 5. The general solution: $y=\tilde C_1\cos x+\tilde C_2\sin x-x\cos x+\sin x\ln\sin x$.

## Problem 16.6

Find the general solution of $x^{2}y''-2xy'+2y=x^{3}\ \ (x>0)$ by Lagrange's method.

**Answer:** $y=C_1x+C_2x^{2}+\dfrac{x^{3}}{2}$

> [!tip]- Solution
> 1. An FSS of the homogeneous equation: $y_1=x,\ y_2=x^{2}$.
> 2. Divide by the leading coefficient: $y''-\dfrac2xy'+\dfrac{2}{x^{2}}y=x$.
> 3. Lagrange's system: $\begin{cases}C_1'x+C_2'x^{2}=0\\ C_1'+2xC_2'=x\end{cases}$.
> 4. Solve it: $C_2'=1,\ C_1'=-x$.
> 5. The general solution: $y=\tilde C_1x+\tilde C_2x^{2}+\dfrac{x^{3}}{2}$.
