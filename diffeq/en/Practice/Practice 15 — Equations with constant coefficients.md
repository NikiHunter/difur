---
type: practice
id: practice-15
tags: [practice, added-by-claude, ode/constant-coefficients]
added_by: claude
status: checked-with-sympy
---
# Practice 15 — Equations with constant coefficients

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Homogeneous linear equation with constant coefficients]], [[Characteristic polynomial]], [[Euler's method]], [[Real fundamental system of solutions]].

## Problem 15.1

Find the general solution of $y''-3y'+2y=0$.

**Answer:** $y=C_1e^{x}+C_2e^{2x}$

> [!tip]- Solution
> 1. The characteristic polynomial: $\lambda^{2}-3\lambda+2=0,\ \lambda_1=1,\ \lambda_2=2$.
> 2. FSS (Euler's method): $e^{x},\ e^{2x}$.
> 3. The general solution: $y=C_1e^{x}+C_2e^{2x}$.

## Problem 15.2

Find the general solution of $y''-y=0$.

**Answer:** $y=C_1e^{x}+C_2e^{-x}$

> [!tip]- Solution
> 1. The characteristic polynomial: $\lambda^{2}-1=0,\ \lambda=\pm1$.
> 2. FSS (Euler's method): $e^{x},\ e^{-x}$.
> 3. The general solution: $y=C_1e^{x}+C_2e^{-x}$.

## Problem 15.3

Find the general solution of $y'''-6y''+11y'-6y=0$.

**Answer:** $y=C_1e^{x}+C_2e^{2x}+C_3e^{3x}$

> [!tip]- Solution
> 1. The characteristic polynomial: $\lambda^{3}-6\lambda^{2}+11\lambda-6=(\lambda-1)(\lambda-2)(\lambda-3)$.
> 2. FSS (Euler's method): $e^{x},\ e^{2x},\ e^{3x}$.
> 3. The general solution: $y=C_1e^{x}+C_2e^{2x}+C_3e^{3x}$.

## Problem 15.4

Solve the Cauchy problem $y''+5y'+6y=0$, $y(0)=1,\ y'(0)=0$.

**Answer:** $y=3e^{-2x}-2e^{-3x}$

> [!tip]- Solution
> 1. The characteristic polynomial: $\lambda^{2}+5\lambda+6=0,\ \lambda_1=-2,\ \lambda_2=-3$.
> 2. The general solution: $y=C_1e^{-2x}+C_2e^{-3x}$.
> 3. From the initial conditions: $C_1+C_2=1,\ -2C_1-3C_2=0\Rightarrow C_1=3,\ C_2=-2$.

## Problem 15.5

Find the general solution of $y'''-y'=0$.

**Answer:** $y=C_1+C_2e^{x}+C_3e^{-x}$

> [!tip]- Solution
> 1. The characteristic polynomial: $\lambda^{3}-\lambda=\lambda(\lambda-1)(\lambda+1)$.
> 2. FSS (Euler's method): $1,\ e^{x},\ e^{-x}$.
> 3. The general solution: $y=C_1+C_2e^{x}+C_3e^{-x}$.

## Problem 15.6

Find the general solution of $y''-4y'+4y=0$.

**Answer:** $y=(C_1+C_2x)e^{2x}$

> [!tip]- Solution
> 1. The characteristic polynomial: $(\lambda-2)^{2}=0,\ \lambda=2\ (k=2)$.
> 2. FSS (Euler's method): $e^{2x},\ xe^{2x}$.
> 3. The general solution: $y=(C_1+C_2x)e^{2x}$.

## Problem 15.7

Find the general solution of $y'''-3y''+3y'-y=0$.

**Answer:** $y=(C_1+C_2x+C_3x^{2})e^{x}$

> [!tip]- Solution
> 1. The characteristic polynomial: $(\lambda-1)^{3}=0,\ \lambda=1\ (k=3)$.
> 2. FSS (Euler's method): $e^{x},\ xe^{x},\ x^{2}e^{x}$.
> 3. The general solution: $y=(C_1+C_2x+C_3x^{2})e^{x}$.

## Problem 15.8

Find the general solution of $y^{(4)}-2y''+y=0$.

**Answer:** $y=(C_1+C_2x)e^{x}+(C_3+C_4x)e^{-x}$

> [!tip]- Solution
> 1. The characteristic polynomial: $(\lambda^{2}-1)^{2}=0,\ \lambda=\pm1\ (k=2)$.
> 2. FSS (Euler's method): $e^{x},\ xe^{x},\ e^{-x},\ xe^{-x}$.
> 3. The general solution: $y=(C_1+C_2x)e^{x}+(C_3+C_4x)e^{-x}$.

## Problem 15.9

Solve the Cauchy problem $y''+2y'+y=0$, $y(0)=2,\ y'(0)=-1$.

**Answer:** $y=(2+x)e^{-x}$

> [!tip]- Solution
> 1. The characteristic polynomial: $(\lambda+1)^{2}=0$.
> 2. The general solution: $y=(C_1+C_2x)e^{-x}$.
> 3. From the initial conditions: $C_1=2,\ C_2-C_1=-1\Rightarrow C_2=1$.

## Problem 15.10

Find the general solution of $y''+4y=0$.

**Answer:** $y=C_1\cos2x+C_2\sin2x$

> [!tip]- Solution
> 1. The characteristic polynomial: $\lambda^{2}+4=0,\ \lambda=\pm2i$.
> 2. FSS (Euler's method): $\cos2x,\ \sin2x$.
> 3. The general solution: $y=C_1\cos2x+C_2\sin2x$.

## Problem 15.11

Find the general solution of $y''-2y'+5y=0$.

**Answer:** $y=e^{x}(C_1\cos2x+C_2\sin2x)$

> [!tip]- Solution
> 1. The characteristic polynomial: $\lambda^{2}-2\lambda+5=0,\ \lambda=1\pm2i$.
> 2. FSS (Euler's method): $e^{x}\cos2x,\ e^{x}\sin2x$.
> 3. The general solution: $y=e^{x}(C_1\cos2x+C_2\sin2x)$.

## Problem 15.12

Solve the Cauchy problem $y''+2y'+10y=0$, $y(0)=0,\ y'(0)=3$.

**Answer:** $y=e^{-x}\sin3x$

> [!tip]- Solution
> 1. The characteristic polynomial: $\lambda^{2}+2\lambda+10=0,\ \lambda=-1\pm3i$.
> 2. The general solution: $y=e^{-x}(C_1\cos3x+C_2\sin3x)$.
> 3. From the initial conditions: $C_1=0,\ 3C_2=3\Rightarrow C_2=1$.

## Problem 15.13

Find the general solution of $y'''+y'=0$.

**Answer:** $y=C_1+C_2\cos x+C_3\sin x$

> [!tip]- Solution
> 1. The characteristic polynomial: $\lambda^{3}+\lambda=\lambda(\lambda^{2}+1),\ \lambda=0,\ \pm i$.
> 2. FSS (Euler's method): $1,\ \cos x,\ \sin x$.
> 3. The general solution: $y=C_1+C_2\cos x+C_3\sin x$.

## Problem 15.14

Find the general solution of $y^{(4)}+2y''+y=0$.

**Answer:** $y=(C_1+C_2x)\cos x+(C_3+C_4x)\sin x$

> [!tip]- Solution
> 1. The characteristic polynomial: $(\lambda^{2}+1)^{2}=0,\ \lambda=\pm i\ (k=2)$.
> 2. FSS (Euler's method): $\cos x,\ x\cos x,\ \sin x,\ x\sin x$.
> 3. The general solution: $y=(C_1+C_2x)\cos x+(C_3+C_4x)\sin x$.

## Problem 15.15

Find the general solution of $y'''-y=0$.

**Answer:** $y=C_1e^{x}+e^{-x/2}\Bigl(C_2\cos\dfrac{\sqrt3x}{2}+C_3\sin\dfrac{\sqrt3x}{2}\Bigr)$

> [!tip]- Solution
> 1. The characteristic polynomial: $\lambda^{3}-1=(\lambda-1)(\lambda^{2}+\lambda+1),\ \lambda=1,\ -\tfrac12\pm\tfrac{\sqrt3}{2}i$.
> 2. FSS (Euler's method): $e^{x},\ e^{-x/2}\cos\tfrac{\sqrt3x}{2},\ e^{-x/2}\sin\tfrac{\sqrt3x}{2}$.
> 3. The general solution: $y=C_1e^{x}+e^{-x/2}\Bigl(C_2\cos\dfrac{\sqrt3x}{2}+C_3\sin\dfrac{\sqrt3x}{2}\Bigr)$.

## Problem 15.16

Find the general solution of $y^{(4)}-y=0$.

**Answer:** $y=C_1e^{x}+C_2e^{-x}+C_3\cos x+C_4\sin x$

> [!tip]- Solution
> 1. The characteristic polynomial: $\lambda^{4}-1=(\lambda^{2}-1)(\lambda^{2}+1),\ \lambda=\pm1,\ \pm i$.
> 2. FSS (Euler's method): $e^{x},\ e^{-x},\ \cos x,\ \sin x$.
> 3. The general solution: $y=C_1e^{x}+C_2e^{-x}+C_3\cos x+C_4\sin x$.
