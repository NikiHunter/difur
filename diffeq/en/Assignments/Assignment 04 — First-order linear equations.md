---
type: idz
id: idz-04
tags: [idz, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Assignment 04 — First-order linear equations

Languages: [[ИДЗ 04 — Линейные уравнения первого порядка|RU]] · **EN** · [[Tarea 04 — Ecuaciones lineales de primer orden|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 4 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every answer is checked with sympy (`python3 scripts/check_solutions.py`). The task counts only with a check, which follows every answer.

**Task.** Solve the equations (the Cauchy problem where given).

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): First-order linear equation, Solving a first-order linear equation. Scheme: $y'+p(x)y=q(x)$; the homogeneous solution $y=Ce^{-\int p\,dx}$; varying the constant $C=C(x)$ gives $C'e^{-\int p\,dx}=q$.

## Variant 1

**Problem.** $y'+2y=e^{-x}$.

**Solution.** Homogeneous: $y=Ce^{-2x}$. Variation: $C'e^{-2x}=e^{-x}$, $C'=e^{x}$, $C=e^{x}+C_1$.

**Answer:** $y=Ce^{-2x}+e^{-x}$.

**Check.** $y'=-2Ce^{-2x}-e^{-x}$, $y'+2y=-e^{-x}+2e^{-x}=e^{-x}$. ✓

## Variant 2

**Problem.** $x^2+xy'=y$, $y(1)=0$.

**Solution.** $y'-\dfrac yx=-x$. Homogeneous: $y=Cx$. Variation: $C'x=-x$, $C=-x+C_1$, $y=C_1x-x^2$. From $y(1)=C_1-1=0$: $C_1=1$.

**Answer:** $y=x-x^2$ (the general solution is $y=Cx-x^2$).

**Check.** $y'=1-2x$, $x^2+x(1-2x)=x-x^2=y$; $y(1)=0$. ✓

## Variant 3

**Problem.** $y'-2xy=2xe^{x^2}$.

**Solution.** Homogeneous: $y=Ce^{x^2}$. Variation: $C'e^{x^2}=2xe^{x^2}$, $C=x^2+C_1$.

**Answer:** $y=e^{x^2}\bigl(x^2+C\bigr)$.

**Check.** $y'=2xe^{x^2}(x^2+C)+2xe^{x^2}=2xy+2xe^{x^2}$. ✓

## Variant 4

**Problem.** $y'+2xy=e^{-x^2}$.

**Solution.** Homogeneous: $y=Ce^{-x^2}$. Variation: $C'e^{-x^2}=e^{-x^2}$, $C=x+C_1$.

**Answer:** $y=e^{-x^2}(x+C)$.

**Check.** $y'=-2xe^{-x^2}(x+C)+e^{-x^2}=-2xy+e^{-x^2}$. ✓

## Variant 5

**Problem.** $y'\cos x-y\sin x=2x$, $y(0)=0$.

**Solution.** $y'-y\operatorname{tg}x=\dfrac{2x}{\cos x}$. Homogeneous: $\dfrac{dy}{y}=\operatorname{tg}x\,dx$, $y=\dfrac{C}{\cos x}$. Variation: $\dfrac{C'}{\cos x}=\dfrac{2x}{\cos x}$, $C=x^2+C_1$. (Shorter: the left-hand side is $(y\cos x)'$.) From $y(0)=C_1=0$.

**Answer:** $y=\dfrac{x^2}{\cos x}$ (the general solution is $y=\dfrac{x^2+C}{\cos x}$).

**Check.** $y'=\dfrac{2x\cos x+x^2\sin x}{\cos^2x}$, $y'\cos x-y\sin x=2x+\dfrac{x^2\sin x}{\cos x}-\dfrac{x^2\sin x}{\cos x}=2x$; $y(0)=0$. ✓

## Variant 6

**Problem.** $xy'-2y=x^3\cos x$.

**Solution.** $y'-\dfrac2xy=x^2\cos x$. Homogeneous: $y=Cx^2$. Variation: $C'x^2=x^2\cos x$, $C=\sin x+C_1$.

**Answer:** $y=x^2(\sin x+C)$.

**Check.** $y'=2x(\sin x+C)+x^2\cos x$, $xy'-2y=x^3\cos x$. ✓

## Variant 7

**Problem.** $y'-y\operatorname{tg}x=\dfrac{1}{\cos^3x}$, $y(0)=0$.

**Solution.** Homogeneous: $y=\dfrac{C}{\cos x}$. Variation: $\dfrac{C'}{\cos x}=\dfrac{1}{\cos^3x}$, $C'=\dfrac{1}{\cos^2x}$, $C=\operatorname{tg}x+C_1$. From $y(0)=C_1=0$.

**Answer:** $y=\dfrac{\operatorname{tg}x}{\cos x}=\dfrac{\sin x}{\cos^2x}$ (the general solution is $y=\dfrac{\operatorname{tg}x+C}{\cos x}$).

**Check.** $y'=\dfrac{\cos^2x+2\sin^2x}{\cos^3x}$, $y\operatorname{tg}x=\dfrac{\sin^2x}{\cos^3x}$, the difference is $\dfrac{\cos^2x+\sin^2x}{\cos^3x}=\dfrac1{\cos^3x}$; $y(0)=0$. ✓

## Variant 8

**Problem.** $y'x\ln x-y=3x^3\ln^2x$.

**Solution.** $y'-\dfrac{y}{x\ln x}=3x^2\ln x$. Homogeneous: $\dfrac{dy}{y}=\dfrac{dx}{x\ln x}$, $y=C\ln x$. Variation: $C'\ln x=3x^2\ln x$, $C=x^3+C_1$.

**Answer:** $y=(x^3+C)\ln x$.

**Check.** $y'=3x^2\ln x+\dfrac{x^3+C}{x}$, $x\ln x\cdot y'-y=3x^3\ln^2x+(x^3+C)\ln x-(x^3+C)\ln x=3x^3\ln^2x$. ✓

## Variant 9

**Problem.** $(2x-y^2)\,y'=2y$.

**Solution.** The equation is linear in $x(y)$: $\dfrac{dx}{dy}=\dfrac{2x-y^2}{2y}$, i.e. $x'-\dfrac xy=-\dfrac y2$. Homogeneous: $x=Cy$. Variation: $C'y=-\dfrac y2$, $C=-\dfrac y2+C_1$. Passing to $x(y)$ we divided by $y$: $y=0$ is a solution too ($y'=0$, $2x\cdot0=0$).

**Answer:** $x=Cy-\dfrac{y^2}{2}$; $y=0$.

**Check.** $\dfrac{dx}{dy}=C-y$, $y'=\dfrac1{C-y}$; $(2x-y^2)\,y'=\dfrac{2Cy-2y^2}{C-y}=2y$. ✓

## Variant 10

**Problem.** $y'+y\cos x=\cos x$, $y(0)=1$.

**Solution.** Homogeneous: $y=Ce^{-\sin x}$. Variation: $C'e^{-\sin x}=\cos x$, $C=e^{\sin x}+C_1$, $y=1+C_1e^{-\sin x}$. From $y(0)=1+C_1=1$: $C_1=0$.

**Answer:** $y=1$ (the general solution is $y=1+Ce^{-\sin x}$).

**Check.** $y=1$: $0+\cos x=\cos x$, $y(0)=1$. ✓ General: $y'=-C\cos x\,e^{-\sin x}=\cos x\,(1-y)$. ✓
