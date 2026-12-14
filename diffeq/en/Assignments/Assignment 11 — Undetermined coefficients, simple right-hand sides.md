---
type: idz
id: idz-11
tags: [idz, added-by-claude, ode/linear-constant]
added_by: claude
status: checked-with-sympy
---
# Assignment 11 — Undetermined coefficients, simple right-hand sides

Languages: [[ИДЗ 11 — Неопределённые коэффициенты, простые правые части|RU]] · **EN** · [[Tarea 11 — Coeficientes indeterminados, segundos miembros simples|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 11 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every answer is checked with sympy by substituting the general solution into the equation (`python3 scripts/check_solutions.py`). The task counts only with a check, which follows every answer.

**Task.** Solve the equations by the method of undetermined coefficients.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Homogeneous linear equation with constant coefficients, Theorem on the general solution of an ILDE-n, Practice 17 — Undetermined coefficients (the method was not covered in the lectures). Scheme: if the right-hand side is $f=P_m(x)e^{\gamma x}$ and $\gamma$ is a root of the characteristic polynomial of multiplicity $s$ ($s=0$ if it is not a root), the particular solution is $y_*=x^sQ_m(x)e^{\gamma x}$ with unknown coefficients of a polynomial $Q_m$ of degree $m$. A constant is the case $\gamma=0$.

## Variant 1

**Problem.** $y''+2y'+2=0$.

**Solution.** $y''+2y'=-2$; $\lambda(\lambda+2)=0$: $\lambda=0,-2$. $\gamma=0$ is a simple root, $y_*=Ax$: $2A=-2$, $A=-1$.

**Answer:** $y=C_1+C_2e^{-2x}-x$.

**Check.** $y_*=-x$: $0+2\cdot(-1)+2=0$. ✓

## Variant 2

**Problem.** $y''+9y-9=0$.

**Solution.** $y''+9y=9$; $\lambda=\pm3i$. $\gamma=0$ is not a root: $y_*=A$, $9A=9$, $A=1$.

**Answer:** $y=C_1\cos3x+C_2\sin3x+1$.

**Check.** $y_*=1$: $0+9-9=0$. ✓

## Variant 3

**Problem.** $y'''+y''=1$.

**Solution.** $\lambda^2(\lambda+1)$: $\lambda=0$ (multiplicity 2), $-1$. $y_*=Ax^2$: $y''=2A$, $y'''=0$, $2A=1$.

**Answer:** $y=C_1+C_2x+C_3e^{-x}+\dfrac{x^2}{2}$.

**Check.** $y_*=\frac{x^2}2$: $y_*'''+y_*''=0+1=1$. ✓

## Variant 4

**Problem.** $5y'''-7y''-3=0$.

**Solution.** $5y'''-7y''=3$; $\lambda^2(5\lambda-7)$: $\lambda=0$ (multiplicity 2), $\dfrac75$. $y_*=Ax^2$: $-14A=3$, $A=-\dfrac3{14}$.

**Answer:** $y=C_1+C_2x+C_3e^{7x/5}-\dfrac{3x^2}{14}$.

**Check.** $y_*''=-\dfrac37$, $y_*'''=0$: $5\cdot0-7\cdot\bigl(-\tfrac37\bigr)-3=0$. ✓

## Variant 5

**Problem.** $y^{IV}-6y'''+6=0$.

**Solution.** $y^{IV}-6y'''=-6$; $\lambda^3(\lambda-6)$: $\lambda=0$ (multiplicity 3), $6$. $y_*=Ax^3$: $y'''=6A$, $y^{IV}=0$, $-36A=-6$, $A=\dfrac16$.

**Answer:** $y=C_1+C_2x+C_3x^2+C_4e^{6x}+\dfrac{x^3}{6}$.

**Check.** $y_*'''=1$, $y_*^{IV}=0$: $0-6+6=0$. ✓

## Variant 6

**Problem.** $3y^{IV}+y'''=2$.

**Solution.** $\lambda^3(3\lambda+1)$: $\lambda=0$ (multiplicity 3), $-\dfrac13$. $y_*=Ax^3$: $6A=2$, $A=\dfrac13$.

**Answer:** $y=C_1+C_2x+C_3x^2+C_4e^{-x/3}+\dfrac{x^3}{3}$.

**Check.** $y_*'''=2$, $y_*^{IV}=0$: $3\cdot0+2=2$. ✓

## Variant 7

**Problem.** $y^{IV}-2y'''+2y''-2y'+y=1$.

**Solution.** $\lambda^4-2\lambda^3+2\lambda^2-2\lambda+1=(\lambda-1)^2(\lambda^2+1)$: $\lambda=1$ (multiplicity 2), $\pm i$. $\gamma=0$ is not a root: $y_*=A=1$.

**Answer:** $y=(C_1+C_2x)e^{x}+C_3\cos x+C_4\sin x+1$.

**Check.** $y_*=1$: $0-0+0-0+1=1$; the factorization: $(\lambda^2-2\lambda+1)(\lambda^2+1)=\lambda^4-2\lambda^3+2\lambda^2-2\lambda+1$. ✓

## Variant 8

**Problem.** $y''-4y'+4y=x^2$.

**Solution.** $(\lambda-2)^2$; $\gamma=0$ is not a root: $y_*=Ax^2+Bx+C$. $2A-4(2Ax+B)+4(Ax^2+Bx+C)=x^2$: $4A=1$, $-8A+4B=0$, $2A-4B+4C=0$; $A=\dfrac14$, $B=\dfrac12$, $C=\dfrac38$.

**Answer:** $y=(C_1+C_2x)e^{2x}+\dfrac{x^2}{4}+\dfrac x2+\dfrac38$.

**Check.** $y_*'=\dfrac x2+\dfrac12$, $y_*''=\dfrac12$: $\dfrac12-2x-2+x^2+2x+\dfrac32=x^2$. ✓

## Variant 9

**Problem.** $y''+8y'=8x$.

**Solution.** $\lambda(\lambda+8)$; $\gamma=0$ is a simple root: $y_*=x(Ax+B)$. $2A+8(2Ax+B)=8x$: $16A=8$, $2A+8B=0$; $A=\dfrac12$, $B=-\dfrac18$.

**Answer:** $y=C_1+C_2e^{-8x}+\dfrac{x^2}{2}-\dfrac x8$.

**Check.** $y_*'=x-\dfrac18$, $y_*''=1$: $1+8x-1=8x$. ✓

## Variant 10

**Problem.** $y''-2ky'+k^2y=e^{x}$ ($k\neq1$).

**Solution.** $(\lambda-k)^2$: $\lambda=k$ (multiplicity 2). $\gamma=1\neq k$ is not a root: $y_*=Ae^{x}$, $A(1-2k+k^2)=1$, $A=\dfrac{1}{(k-1)^2}$.

**Answer:** $y=(C_1+C_2x)e^{kx}+\dfrac{e^{x}}{(k-1)^2}$.

**Check.** $y_*''-2ky_*'+k^2y_*=\dfrac{(1-2k+k^2)e^x}{(k-1)^2}=e^x$. ✓
