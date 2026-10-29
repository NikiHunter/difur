---
type: practice
id: practice-18
tags: [practice, added-by-claude, ode/linear-systems]
added_by: claude
status: checked-with-sympy
---
# Practice 18 — Linear systems with a constant matrix

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Homogeneous linear system with a constant matrix]], [[Euler's method for linear systems]], [[Fundamental matrix]].

## Problem 18.1

Solve the system $\begin{cases}\dot x=x+2y\\ \dot y=2x+y\end{cases}$.

**Answer:** $X=C_1e^{3t}\begin{pmatrix}1\\1\end{pmatrix}+C_2e^{-t}\begin{pmatrix}1\\-1\end{pmatrix}$

> [!tip]- Solution
> 1. The eigenvalues: $\lambda^{2}-2\lambda-3=0,\ \lambda_1=3,\ \lambda_2=-1$.
> 2. The eigenvectors: $\gamma_1=(1,1)^{T},\ \gamma_2=(1,-1)^{T}$.
> 3. The general solution: $X=C_1e^{3t}\begin{pmatrix}1\\1\end{pmatrix}+C_2e^{-t}\begin{pmatrix}1\\-1\end{pmatrix}$.

## Problem 18.2

Solve the system $\begin{cases}\dot x=4x-y\\ \dot y=2x+y\end{cases}$.

**Answer:** $X=C_1e^{2t}\begin{pmatrix}1\\2\end{pmatrix}+C_2e^{3t}\begin{pmatrix}1\\1\end{pmatrix}$

> [!tip]- Solution
> 1. The eigenvalues: $\lambda^{2}-5\lambda+6=0,\ \lambda_1=2,\ \lambda_2=3$.
> 2. The eigenvectors: $\gamma_1=(1,2)^{T},\ \gamma_2=(1,1)^{T}$.
> 3. The general solution: $X=C_1e^{2t}\begin{pmatrix}1\\2\end{pmatrix}+C_2e^{3t}\begin{pmatrix}1\\1\end{pmatrix}$.

## Problem 18.3

Solve the system $\begin{cases}\dot x=-2x+y\\ \dot y=x-2y\end{cases}$.

**Answer:** $X=C_1e^{-t}\begin{pmatrix}1\\1\end{pmatrix}+C_2e^{-3t}\begin{pmatrix}1\\-1\end{pmatrix}$

> [!tip]- Solution
> 1. The eigenvalues: $\lambda^{2}+4\lambda+3=0,\ \lambda_1=-1,\ \lambda_2=-3$.
> 2. The eigenvectors: $\gamma_1=(1,1)^{T},\ \gamma_2=(1,-1)^{T}$.
> 3. The general solution: $X=C_1e^{-t}\begin{pmatrix}1\\1\end{pmatrix}+C_2e^{-3t}\begin{pmatrix}1\\-1\end{pmatrix}$.

## Problem 18.4

Solve the system $\begin{cases}\dot x=x\\ \dot y=x+2y\\ \dot z=y+3z\end{cases}$.

**Answer:** $X=C_1e^{t}(2,-2,1)^{T}+C_2e^{2t}(0,1,-1)^{T}+C_3e^{3t}(0,0,1)^{T}$

> [!tip]- Solution
> 1. The eigenvalues: $\lambda_1=1,\ \lambda_2=2,\ \lambda_3=3$.
> 2. The eigenvectors: $(2,-2,1)^{T},\ (0,1,-1)^{T},\ (0,0,1)^{T}$.
> 3. The general solution: $X=C_1e^{t}(2,-2,1)^{T}+C_2e^{2t}(0,1,-1)^{T}+C_3e^{3t}(0,0,1)^{T}$.

## Problem 18.5

Solve the system $\begin{cases}\dot x=-y\\ \dot y=x\end{cases}$.

**Answer:** $X=C_1\begin{pmatrix}\cos t\\\sin t\end{pmatrix}+C_2\begin{pmatrix}-\sin t\\\cos t\end{pmatrix}$

> [!tip]- Solution
> 1. The eigenvalues: $\lambda^{2}+1=0,\ \lambda=\pm i$.
> 2. The real and imaginary parts of the complex solution: $e^{it}(1,-i)^{T}=(\cos t,\sin t)^{T}+i(\sin t,-\cos t)^{T}$.
> 3. The general solution: $X=C_1\begin{pmatrix}\cos t\\\sin t\end{pmatrix}+C_2\begin{pmatrix}-\sin t\\\cos t\end{pmatrix}$.

## Problem 18.6

Solve the system $\begin{cases}\dot x=x-y\\ \dot y=x+y\end{cases}$.

**Answer:** $X=e^{t}\Bigl[C_1\begin{pmatrix}\cos t\\\sin t\end{pmatrix}+C_2\begin{pmatrix}\sin t\\-\cos t\end{pmatrix}\Bigr]$

> [!tip]- Solution
> 1. The eigenvalues: $\lambda^{2}-2\lambda+2=0,\ \lambda=1\pm i$.
> 2. The real and imaginary parts of the complex solution: $e^{(1+i)t}(1,-i)^{T}=e^{t}(\cos t,\sin t)^{T}+ie^{t}(\sin t,-\cos t)^{T}$.
> 3. The general solution: $X=e^{t}\Bigl[C_1\begin{pmatrix}\cos t\\\sin t\end{pmatrix}+C_2\begin{pmatrix}\sin t\\-\cos t\end{pmatrix}\Bigr]$.

## Problem 18.7

Solve the system $\begin{cases}\dot x=3x-2y\\ \dot y=4x-y\end{cases}$.

**Answer:** $X=e^{t}\Bigl[C_1\begin{pmatrix}\cos2t\\\cos2t+\sin2t\end{pmatrix}+C_2\begin{pmatrix}\sin2t\\\sin2t-\cos2t\end{pmatrix}\Bigr]$

> [!tip]- Solution
> 1. The eigenvalues: $\lambda^{2}-2\lambda+5=0,\ \lambda=1\pm2i$.
> 2. The eigenvectors: $\lambda=1+2i:\ \gamma=(1,1-i)^{T}$.
> 3. The real and imaginary parts of the complex solution: $\operatorname{Re},\ \operatorname{Im}\ e^{(1+2i)t}\gamma$.
> 4. The general solution: $X=e^{t}\Bigl[C_1\begin{pmatrix}\cos2t\\\cos2t+\sin2t\end{pmatrix}+C_2\begin{pmatrix}\sin2t\\\sin2t-\cos2t\end{pmatrix}\Bigr]$.

## Problem 18.8

Solve the system $\begin{cases}\dot x=x+y\\ \dot y=y\end{cases}$.

**Answer:** $x=(C_1+C_2t)e^{t}$, $y=C_2e^{t}$

> [!tip]- Solution
> 1. The eigenvalues: $(\lambda-1)^{2}=0$.
> 2. An eigenvalue of multiplicity 2; look for a solution of the form $X=(\alpha+\beta t)e^{t}$.
> 3. The general solution: $x=(C_1+C_2t)e^{t},\ y=C_2e^{t}$.

## Problem 18.9

Solve the system $\begin{cases}\dot x=3x-y\\ \dot y=x+y\end{cases}$.

**Answer:** $x=(C_1+C_2t)e^{2t}$, $y=(C_1-C_2+C_2t)e^{2t}$

> [!tip]- Solution
> 1. The eigenvalues: $\lambda^{2}-4\lambda+4=0,\ \lambda=2$.
> 2. An eigenvalue of multiplicity 2; look for a solution of the form $X=(\alpha+\beta t)e^{2t}$.
> 3. The general solution: $x=(C_1+C_2t)e^{2t},\ y=(C_1-C_2+C_2t)e^{2t}$.

## Problem 18.10

Solve the system $\begin{cases}\dot x=2x\\ \dot y=2y\end{cases}$.

**Answer:** $x=C_1e^{2t}$, $y=C_2e^{2t}$

> [!tip]- Solution
> 1. An eigenvalue of multiplicity 2 with two independent eigenvectors: $\lambda=2,\ (1,0)^{T},\ (0,1)^{T}$.
> 2. The general solution: $X=e^{2t}(C_1,C_2)^{T}$.
>
> Here the rank of $\mathbb A-2\mathbb E$ is $0$: the polynomials in the solution degenerate into constants.
