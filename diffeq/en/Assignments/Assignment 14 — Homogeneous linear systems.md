---
type: idz
id: idz-14
tags: [idz, added-by-claude, ode/systems]
added_by: claude
status: checked-with-sympy
---
# Assignment 14 — Homogeneous linear systems

Languages: [[ИДЗ 14 — Однородные линейные системы|RU]] · **EN** · [[Tarea 14 — Sistemas lineales homogéneos|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 14 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every answer is checked with sympy by substituting it into both equations (`python3 scripts/check_solutions.py`). The task counts only with a check, which follows every answer.

**Task.** Solve the systems of differential equations.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Homogeneous linear system with a constant matrix, Euler's method for linear systems, Theorem on the general solution of a homogeneous linear system, Fundamental matrix. Scheme (Euler's method): $X'=\mathbb AX$, $\det(\mathbb A-\lambda E)=0$; a simple eigenvalue gives the solution $e^{\lambda t}v$, where $(\mathbb A-\lambda E)v=0$; a complex $\lambda$ gives the real and imaginary parts of $e^{\lambda t}v$; a double $\lambda$ with one eigenvector gives one more solution $e^{\lambda t}(tv+w)$, where $(\mathbb A-\lambda E)w=v$.

## Variant 1

**Problem.** $\dfrac{dx}{dt}=2x+y$, $\dfrac{dy}{dt}=3x+4y$.

**Solution.** $\lambda^2-6\lambda+5=0$: $\lambda=1$, $v=(1,-1)$; $\lambda=5$, $v=(1,3)$.

**Answer:** $x=C_1e^{t}+C_2e^{5t}$, $y=-C_1e^{t}+3C_2e^{5t}$.

**Check.** $x'=C_1e^t+5C_2e^{5t}=2x+y$; $y'=-C_1e^t+15C_2e^{5t}=3x+4y$. ✓

## Variant 2

**Problem.** $\dfrac{dx}{dt}=x-y$, $\dfrac{dy}{dt}=y-4x$.

**Solution.** $\mathbb A=\begin{pmatrix}1&-1\\-4&1\end{pmatrix}$, $\lambda^2-2\lambda-3=0$: $\lambda=3$, $v=(1,-2)$; $\lambda=-1$, $v=(1,2)$.

**Answer:** $x=C_1e^{3t}+C_2e^{-t}$, $y=-2C_1e^{3t}+2C_2e^{-t}$.

**Check.** $x'=3C_1e^{3t}-C_2e^{-t}=x-y$; $y'=-6C_1e^{3t}-2C_2e^{-t}=y-4x$. ✓

## Variant 3

**Problem.** $\dfrac{dx}{dt}+x-8y=0$, $\dfrac{dy}{dt}-x-y=0$.

**Solution.** $x'=-x+8y$, $y'=x+y$; $\lambda^2-9=0$: $\lambda=3$, $v=(2,1)$; $\lambda=-3$, $v=(4,-1)$.

**Answer:** $x=2C_1e^{3t}+4C_2e^{-3t}$, $y=C_1e^{3t}-C_2e^{-3t}$.

**Check.** $x'=6C_1e^{3t}-12C_2e^{-3t}=-x+8y$; $y'=3C_1e^{3t}+3C_2e^{-3t}=x+y$. ✓

## Variant 4

**Problem.** $\dfrac{dx}{dt}=x+y$, $\dfrac{dy}{dt}=3y-2x$.

**Solution.** $\lambda^2-4\lambda+5=0$, $\lambda=2\pm i$; for $\lambda=2+i$: $v=(1,1+i)$. $e^{(2+i)t}v$: the real part is $e^{2t}(\cos t,\ \cos t-\sin t)$, the imaginary part $e^{2t}(\sin t,\ \sin t+\cos t)$.

**Answer:** $x=e^{2t}(C_1\cos t+C_2\sin t)$, $y=e^{2t}\bigl(C_1(\cos t-\sin t)+C_2(\cos t+\sin t)\bigr)$.

**Check.** $x'=e^{2t}\bigl((2C_1+C_2)\cos t+(2C_2-C_1)\sin t\bigr)=x+y$; $y'=e^{2t}\bigl((C_1+3C_2)\cos t+(C_2-3C_1)\sin t\bigr)=3y-2x$. ✓

## Variant 5

**Problem.** $\dfrac{dx}{dt}=x-3y$, $\dfrac{dy}{dt}=3x+y$.

**Solution.** $\lambda=1\pm3i$; for $1+3i$: $v=(1,-i)$. $e^{(1+3i)t}v$: the real part is $e^{t}(\cos3t,\ \sin3t)$, the imaginary part $e^{t}(\sin3t,\ -\cos3t)$.

**Answer:** $x=e^{t}(C_1\cos3t+C_2\sin3t)$, $y=e^{t}(C_1\sin3t-C_2\cos3t)$.

**Check.** $x'=e^t\bigl((C_1+3C_2)\cos3t+(C_2-3C_1)\sin3t\bigr)=x-3y$; $y'=e^t\bigl((C_1+3C_2)\sin3t+(3C_1-C_2)\cos3t\bigr)=3x+y$. ✓

## Variant 6

**Problem.** $\dfrac{dx}{dt}+x+5y=0$, $\dfrac{dy}{dt}-x-y=0$.

**Solution.** $\mathbb A=\begin{pmatrix}-1&-5\\1&1\end{pmatrix}$, $\lambda^2+4=0$, $\lambda=\pm2i$; for $2i$: $v=(5,\,-1-2i)$. $e^{2it}v$: the real part is $(5\cos2t,\ 2\sin2t-\cos2t)$, the imaginary part $(5\sin2t,\ -\sin2t-2\cos2t)$.

**Answer:** $x=5C_1\cos2t+5C_2\sin2t$, $y=C_1(2\sin2t-\cos2t)-C_2(\sin2t+2\cos2t)$.

**Check.** $y'=(4C_1-2C_2)\cos2t+(2C_1+4C_2)\sin2t=x+y$; $x'=-10C_1\sin2t+10C_2\cos2t$ and $-x-5y=-10C_1\sin2t+10C_2\cos2t$. ✓

## Variant 7

**Problem.** $\dfrac{dx}{dt}=2x+y$, $\dfrac{dy}{dt}=4y-x$.

**Solution.** $\lambda^2-6\lambda+9=0$, $\lambda=3$ of multiplicity 2; $\mathbb A-3E=\begin{pmatrix}-1&1\\-1&1\end{pmatrix}$, $v=(1,1)$, the generalized eigenvector $w=(0,1)$. $X=C_1e^{3t}v+C_2e^{3t}(tv+w)$.

**Answer:** $x=e^{3t}(C_1+C_2t)$, $y=e^{3t}\bigl(C_1+C_2(t+1)\bigr)$.

**Check.** $x'=e^{3t}(3C_1+3C_2t+C_2)=2x+y$; $y'=e^{3t}(3C_1+3C_2t+4C_2)=4y-x$. ✓

## Variant 8

**Problem.** $\dfrac{dx}{dt}=3x-y$, $\dfrac{dy}{dt}=4x-y$.

**Solution.** $\lambda^2-2\lambda+1=0$, $\lambda=1$ of multiplicity 2; $\mathbb A-E=\begin{pmatrix}2&-1\\4&-2\end{pmatrix}$, $v=(1,2)$, $w=(0,-1)$.

**Answer:** $x=e^{t}(C_1+C_2t)$, $y=e^{t}\bigl(2C_1+C_2(2t-1)\bigr)$.

**Check.** $x'=e^t(C_1+C_2+C_2t)=3x-y$; $y'=e^t(2C_1+C_2+2C_2t)=4x-y$. ✓

## Variant 9

**Problem.** $\dfrac{dx}{dt}=2y-3x$, $\dfrac{dy}{dt}=y-2x$.

**Solution.** $\lambda^2+2\lambda+1=0$, $\lambda=-1$ of multiplicity 2; $\mathbb A+E=\begin{pmatrix}-2&2\\-2&2\end{pmatrix}$, $v=(1,1)$, $w=\bigl(0,\tfrac12\bigr)$; take $2C_2$ instead of $C_2$ to get rid of the fraction.

**Answer:** $x=e^{-t}(C_1+2C_2t)$, $y=e^{-t}\bigl(C_1+C_2(2t+1)\bigr)$.

**Check.** $x'=e^{-t}(-C_1-2C_2t+2C_2)=2y-3x$; $y'=e^{-t}(-C_1-2C_2t+C_2)=y-2x$. ✓

## Variant 10

**Problem.** $\dfrac{dx}{dt}-5x-3y=0$, $\dfrac{dy}{dt}+3x+y=0$.

**Solution.** $x'=5x+3y$, $y'=-3x-y$; $\lambda^2-4\lambda+4=0$, $\lambda=2$ of multiplicity 2; $\mathbb A-2E=\begin{pmatrix}3&3\\-3&-3\end{pmatrix}$, $v=(1,-1)$, $w=\bigl(\tfrac13,0\bigr)$; take $3C_2$ instead of $C_2$.

**Answer:** $x=e^{2t}\bigl(C_1+C_2(3t+1)\bigr)$, $y=-e^{2t}(C_1+3C_2t)$.

**Check.** $x'=e^{2t}(2C_1+6C_2t+5C_2)=5x+3y$; $y'=-e^{2t}(2C_1+6C_2t+3C_2)=-3x-y$. ✓
