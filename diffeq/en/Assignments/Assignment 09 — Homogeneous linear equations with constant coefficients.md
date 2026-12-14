---
type: idz
id: idz-09
tags: [idz, added-by-claude, ode/linear-constant]
added_by: claude
status: checked-with-sympy
---
# Assignment 09 — Homogeneous linear equations with constant coefficients

Languages: [[ИДЗ 09 — Однородные ЛДУ с постоянными коэффициентами|RU]] · **EN** · [[Tarea 09 — Ecuaciones lineales homogéneas con coeficientes constantes|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 9 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every answer is checked with sympy by substituting the general solution into the equation (`python3 scripts/check_solutions.py`). The task counts only with a check, which follows every answer.

**Task.** Solve the equations.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Homogeneous linear equation with constant coefficients, Characteristic polynomial, Euler's method, Real fundamental system of solutions, Fundamental system of solutions. Scheme: the characteristic polynomial $P(\lambda)$; a root $\lambda$ of multiplicity $k$ gives $e^{\lambda x},xe^{\lambda x},\dots,x^{k-1}e^{\lambda x}$; a pair $\alpha\pm i\beta$ of multiplicity $k$ gives $x^je^{\alpha x}\cos\beta x$, $x^je^{\alpha x}\sin\beta x$, $j<k$. The check: $P(\lambda_0)=0$ for every root, and for a multiple root also $P'(\lambda_0)=0$, …, $P^{(k-1)}(\lambda_0)=0$; the number of functions equals the order of the equation.

## Variant 1

**Problem.** $y^{IV}-y=0$.

**Solution.** $\lambda^4-1=(\lambda^2-1)(\lambda^2+1)$: $\lambda=\pm1$, $\pm i$.

**Answer:** $y=C_1e^{x}+C_2e^{-x}+C_3\cos x+C_4\sin x$.

**Check.** $P(\pm1)=1-1=0$, $P(\pm i)=i^4-1=0$; four functions for order 4. ✓

## Variant 2

**Problem.** $y^{IV}+4y=0$.

**Solution.** $\lambda^4+4=(\lambda^2+2\lambda+2)(\lambda^2-2\lambda+2)$: $\lambda=1\pm i$, $-1\pm i$.

**Answer:** $y=e^{x}(C_1\cos x+C_2\sin x)+e^{-x}(C_3\cos x+C_4\sin x)$.

**Check.** $(1+i)^4=\bigl((1+i)^2\bigr)^2=(2i)^2=-4$, $(-1+i)^4=(-2i)^2=-4$, i.e. $P=0$. ✓

## Variant 3

**Problem.** $y^{VI}+64y=0$.

**Solution.** $\lambda^6=-64=64e^{i\pi}$, $\lambda_k=2e^{i(\pi+2\pi k)/6}$: $\pm2i$, $\sqrt3\pm i$, $-\sqrt3\pm i$. (Alternatively: $\lambda^6+64=(\lambda^2+4)(\lambda^4-4\lambda^2+16)$.)

**Answer:** $y=C_1\cos2x+C_2\sin2x+e^{\sqrt3x}(C_3\cos x+C_4\sin x)+e^{-\sqrt3x}(C_5\cos x+C_6\sin x)$.

**Check.** $(2i)^6=64i^6=-64$; $\sqrt3+i=2e^{i\pi/6}$ and $-\sqrt3+i=2e^{5i\pi/6}$, their sixth powers are $64e^{i\pi}=-64$ and $64e^{5i\pi}=-64$; the same for the conjugate roots. Six functions for order 6. ✓

## Variant 4

**Problem.** $y^{V}-6y^{IV}+9y'''=0$.

**Solution.** $\lambda^5-6\lambda^4+9\lambda^3=\lambda^3(\lambda-3)^2$: $\lambda=0$ of multiplicity 3, $\lambda=3$ of multiplicity 2.

**Answer:** $y=C_1+C_2x+C_3x^2+(C_4+C_5x)e^{3x}$.

**Check.** $\lambda=0$ is a root of multiplicity 3 (the factor $\lambda^3$); $P'(\lambda)=\lambda^2(\lambda-3)(5\lambda-9)$, $P(3)=P'(3)=0$. ✓

## Variant 5

**Problem.** $y^{V}-10y'''+9y'=0$.

**Solution.** $\lambda(\lambda^4-10\lambda^2+9)=\lambda(\lambda^2-1)(\lambda^2-9)$: $\lambda=0,\pm1,\pm3$.

**Answer:** $y=C_1+C_2e^{x}+C_3e^{-x}+C_4e^{3x}+C_5e^{-3x}$.

**Check.** $P(\pm1)=\pm(1-10+9)=0$, $P(\pm3)=\pm3(81-90+9)=0$, $P(0)=0$. ✓

## Variant 6

**Problem.** $y^{IV}+2y''+y=0$.

**Solution.** $\lambda^4+2\lambda^2+1=(\lambda^2+1)^2$: $\lambda=\pm i$ of multiplicity 2.

**Answer:** $y=(C_1+C_2x)\cos x+(C_3+C_4x)\sin x$.

**Check.** $P(i)=1-2+1=0$, $P'(\lambda)=4\lambda(\lambda^2+1)$, $P'(i)=0$. ✓

## Variant 7

**Problem.** $y'''-3y''+3y'-y=0$.

**Solution.** $\lambda^3-3\lambda^2+3\lambda-1=(\lambda-1)^3$: $\lambda=1$ of multiplicity 3.

**Answer:** $y=(C_1+C_2x+C_3x^2)e^{x}$.

**Check.** $P(1)=P'(1)=P''(1)=0$ for $P=(\lambda-1)^3$. For example, $y=x^2e^x$: $y'=(x^2+2x)e^x$, $y''=(x^2+4x+2)e^x$, $y'''=(x^2+6x+6)e^x$, and $y'''-3y''+3y'-y=e^x\bigl[(x^2+6x+6)-3(x^2+4x+2)+3(x^2+2x)-x^2\bigr]=0$. ✓

## Variant 8

**Problem.** $y'''-y''-y'+y=0$.

**Solution.** $\lambda^3-\lambda^2-\lambda+1=\lambda^2(\lambda-1)-(\lambda-1)=(\lambda-1)^2(\lambda+1)$.

**Answer:** $y=(C_1+C_2x)e^{x}+C_3e^{-x}$.

**Check.** $P(1)=0$, $P'(\lambda)=3\lambda^2-2\lambda-1$, $P'(1)=0$; $P(-1)=-1-1+1+1=0$. ✓

## Variant 9

**Problem.** $y^{IV}-5y''+4y=0$.

**Solution.** $\lambda^4-5\lambda^2+4=(\lambda^2-1)(\lambda^2-4)$: $\lambda=\pm1,\pm2$.

**Answer:** $y=C_1e^{x}+C_2e^{-x}+C_3e^{2x}+C_4e^{-2x}$.

**Check.** $P(\pm1)=1-5+4=0$, $P(\pm2)=16-20+4=0$. ✓

## Variant 10

**Problem.** $y^{V}+8y'''+16y'=0$.

**Solution.** $\lambda(\lambda^4+8\lambda^2+16)=\lambda(\lambda^2+4)^2$: $\lambda=0$, $\lambda=\pm2i$ of multiplicity 2.

**Answer:** $y=C_1+(C_2+C_3x)\cos2x+(C_4+C_5x)\sin2x$.

**Check.** $P(2i)=2i\bigl((2i)^2+4\bigr)^2=0$; $P'(\lambda)=(\lambda^2+4)^2+4\lambda^2(\lambda^2+4)$, $P'(2i)=0$; $P(0)=0$. ✓
