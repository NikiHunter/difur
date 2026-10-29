---
type: idz
id: idz-10
tags: [idz, added-by-claude, ode/linear-constant]
added_by: claude
status: checked-with-sympy
---
# Assignment 10 — Variation of constants

Languages: [[ИДЗ 10 — Метод вариации постоянных|RU]] · **EN** · [[Tarea 10 — Variación de las constantes|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 10 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every answer is checked with sympy by substituting the general solution into the equation (`python3 scripts/check_solutions.py`). The task counts only with a check, which follows every answer.

**Task.** Solve the equations.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Lagrange's method, Theorem justifying Lagrange's method, Inhomogeneous linear equation of order n, Theorem on the general solution of an ILDE-n. Scheme for $y''+a_1y'+a_2y=f(x)$: an FSS $y_1$, $y_2$ of the homogeneous equation; $y=C_1(x)y_1+C_2(x)y_2$, where
$$
\begin{cases}C_1'y_1+C_2'y_2=0,\\ C_1'y_1'+C_2'y_2'=f,\end{cases}\qquad C_1'=-\frac{y_2f}{W},\quad C_2'=\frac{y_1f}{W},\quad W=y_1y_2'-y_1'y_2.
$$
It is convenient to check the particular solution $y_*$ (general solution $=$ general homogeneous solution $+$ $y_*$). If $y=e^{\lambda x}u$, then $y''+a_1y'+a_2y=e^{\lambda x}\bigl(u''+(2\lambda+a_1)u'+P(\lambda)u\bigr)$, which shortens the computations.

## Variant 1

**Problem.** $y''+y=\dfrac{1}{\sin x}$.

**Solution.** $y_1=\cos x$, $y_2=\sin x$, $W=1$. $C_1'=-\sin x\cdot\dfrac1{\sin x}=-1$, $C_2'=\dfrac{\cos x}{\sin x}$; $C_1(x)=-x+\tilde C_1$, $C_2(x)=\ln|\sin x|+\tilde C_2$.

**Answer:** $y=(C_1-x)\cos x+\bigl(C_2+\ln|\sin x|\bigr)\sin x$.

**Check.** $y_*=-x\cos x+\sin x\ln|\sin x|$: $y_*'=x\sin x+\cos x\ln|\sin x|$, $y_*''=\sin x+x\cos x-\sin x\ln|\sin x|+\dfrac{\cos^2x}{\sin x}$; $y_*''+y_*=\sin x+\dfrac{\cos^2x}{\sin x}=\dfrac1{\sin x}$. ✓

## Variant 2

**Problem.** $y''-y'=\dfrac{1}{e^x+1}$.

**Solution.** $y_1=1$, $y_2=e^{x}$, $W=e^{x}$. $C_1'=-\dfrac{1}{e^x+1}$, $C_1=\ln(1+e^{-x})$; $C_2'=\dfrac{e^{-x}}{e^x+1}$, and with the substitution $t=e^{-x}$: $C_2=\displaystyle\int\Bigl(-\frac{t}{1+t}\Bigr)dt=-e^{-x}+\ln(1+e^{-x})$. The particular solution is $(1+e^x)\ln(1+e^{-x})-1$; $-1$ goes into $C_1$.

**Answer:** $y=C_1+C_2e^{x}+(1+e^{x})\ln(1+e^{-x})$.

**Check.** $y_*=(1+e^x)\ln(1+e^{-x})$: $y_*'=e^x\ln(1+e^{-x})-1$, $y_*''=e^x\ln(1+e^{-x})-\dfrac{e^x}{e^x+1}$; $y_*''-y_*'=1-\dfrac{e^x}{e^x+1}=\dfrac1{e^x+1}$. ✓

## Variant 3

**Problem.** $y''+y=\dfrac{1}{\cos^3x}$.

**Solution.** $y_1=\cos x$, $y_2=\sin x$, $W=1$. $C_1'=-\dfrac{\sin x}{\cos^3x}$, $C_1=-\dfrac{1}{2\cos^2x}$; $C_2'=\dfrac{1}{\cos^2x}$, $C_2=\operatorname{tg}x$. $y_*=-\dfrac{1}{2\cos x}+\dfrac{\sin^2x}{\cos x}=-\cos x+\dfrac{1}{2\cos x}$, and $-\cos x$ goes into $C_1\cos x$.

**Answer:** $y=C_1\cos x+C_2\sin x+\dfrac{1}{2\cos x}$.

**Check.** $y_*=\dfrac{1}{2\cos x}$: $y_*'=\dfrac{\sin x}{2\cos^2x}$, $y_*''=\dfrac{\cos^2x+2\sin^2x}{2\cos^3x}$; $y_*''+y_*=\dfrac{\cos^2x+2\sin^2x+\cos^2x}{2\cos^3x}=\dfrac{1}{\cos^3x}$. ✓

## Variant 4

**Problem.** $y''+4y=2\operatorname{tg}x$.

**Solution.** $y_1=\cos2x$, $y_2=\sin2x$, $W=2$. $C_1'=-\sin2x\operatorname{tg}x=-2\sin^2x=\cos2x-1$, $C_1=\dfrac{\sin2x}{2}-x$; $C_2'=\cos2x\operatorname{tg}x=\sin2x-\operatorname{tg}x$, $C_2=-\dfrac{\cos2x}{2}+\ln|\cos x|$. $y_*=-x\cos2x+\sin2x\ln|\cos x|$.

**Answer:** $y=C_1\cos2x+C_2\sin2x-x\cos2x+\sin2x\ln|\cos x|$.

**Check.** $y_*'=-1+2x\sin2x+2\cos2x\ln|\cos x|$ (since $\sin2x\operatorname{tg}x=1-\cos2x$), $y_*''=2\sin2x+4x\cos2x-4\sin2x\ln|\cos x|-2\cos2x\operatorname{tg}x$; $y_*''+4y_*=2\sin2x-2\cos2x\operatorname{tg}x=\dfrac{2(\sin2x\cos x-\cos2x\sin x)}{\cos x}=2\operatorname{tg}x$. ✓

## Variant 5

**Problem.** $y''-2y'+y=\dfrac{e^x}{x^2+1}$.

**Solution.** $y_1=e^{x}$, $y_2=xe^{x}$, $W=e^{2x}$. $C_1'=-\dfrac{x}{x^2+1}$, $C_1=-\dfrac12\ln(1+x^2)$; $C_2'=\dfrac{1}{1+x^2}$, $C_2=\operatorname{arctg}x$.

**Answer:** $y=e^{x}\Bigl(C_1+C_2x-\dfrac12\ln(1+x^2)+x\operatorname{arctg}x\Bigr)$.

**Check.** $y_*=e^xu$, $u=x\operatorname{arctg}x-\frac12\ln(1+x^2)$; here $\lambda=1$ is a double root, so $y''-2y'+y=e^xu''$. $u'=\operatorname{arctg}x$, $u''=\dfrac1{1+x^2}$. ✓

## Variant 6

**Problem.** $y''+2y'+2y=\dfrac{1}{e^x\sin x}$.

**Solution.** $\lambda=-1\pm i$: $y_1=e^{-x}\cos x$, $y_2=e^{-x}\sin x$, $W=e^{-2x}$. $C_1'=-\dfrac{e^{-x}\sin x\cdot e^{-x}}{\sin x\cdot e^{-2x}}=-1$, $C_2'=\dfrac{\cos x}{\sin x}$.

**Answer:** $y=e^{-x}\bigl((C_1-x)\cos x+(C_2+\ln|\sin x|)\sin x\bigr)$.

**Check.** $y=e^{-x}u$: $y''+2y'+2y=e^{-x}(u''+u)$. For $u=-x\cos x+\sin x\ln|\sin x|$ (variant 1) $u''+u=\dfrac1{\sin x}$. ✓

## Variant 7

**Problem.** $y''+y=\dfrac{2}{\sin^3x}$.

**Solution.** $C_1'=-\dfrac{2}{\sin^2x}$, $C_1=2\operatorname{ctg}x$; $C_2'=\dfrac{2\cos x}{\sin^3x}$, $C_2=-\dfrac{1}{\sin^2x}$. $y_*=\dfrac{2\cos^2x-1}{\sin x}=\dfrac{1}{\sin x}-2\sin x$, and $-2\sin x$ goes into $C_2\sin x$.

**Answer:** $y=C_1\cos x+C_2\sin x+\dfrac{1}{\sin x}$.

**Check.** $y_*=\dfrac1{\sin x}$: $y_*'=-\dfrac{\cos x}{\sin^2x}$, $y_*''=\dfrac{\sin^2x+2\cos^2x}{\sin^3x}$; $y_*''+y_*=\dfrac{2\sin^2x+2\cos^2x}{\sin^3x}=\dfrac{2}{\sin^3x}$. ✓

## Variant 8

**Problem.** $y''-y'=e^{2x}\cos e^x$.

**Solution.** $y_1=1$, $y_2=e^{x}$, $W=e^{x}$. $C_1'=-e^{2x}\cos e^x$, with the substitution $t=e^x$: $C_1=-\displaystyle\int t\cos t\,dt=-(e^x\sin e^x+\cos e^x)$; $C_2'=e^x\cos e^x$, $C_2=\sin e^x$. $y_*=-e^x\sin e^x-\cos e^x+e^x\sin e^x=-\cos e^x$.

**Answer:** $y=C_1+C_2e^{x}-\cos e^{x}$.

**Check.** $y_*'=e^x\sin e^x$, $y_*''=e^x\sin e^x+e^{2x}\cos e^x$; $y_*''-y_*'=e^{2x}\cos e^x$. ✓

## Variant 9

**Problem.** $y''-2y'+y=\dfrac{e^x}{x}$.

**Solution.** $y_1=e^{x}$, $y_2=xe^{x}$, $W=e^{2x}$. $C_1'=-1$, $C_1=-x$; $C_2'=\dfrac1x$, $C_2=\ln|x|$. $y_*=-xe^x+xe^x\ln|x|$; $-xe^x$ goes into $C_2xe^x$.

**Answer:** $y=e^{x}\bigl(C_1+C_2x+x\ln|x|\bigr)$.

**Check.** $y_*=e^xu$, $u=x\ln|x|$: $y''-2y'+y=e^xu''$, $u'=\ln|x|+1$, $u''=\dfrac1x$. ✓

## Variant 10

**Problem.** $y''+3y'+2y=\dfrac{1}{e^x+1}$.

**Solution.** $\lambda=-1,-2$: $y_1=e^{-x}$, $y_2=e^{-2x}$, $W=-e^{-3x}$. $C_1'=\dfrac{e^x}{e^x+1}$, $C_1=\ln(1+e^x)$; $C_2'=-\dfrac{e^{2x}}{e^x+1}$, with the substitution $t=e^x$: $C_2=-\displaystyle\int\frac{t\,dt}{t+1}=\ln(1+e^x)-e^x$. $y_*=(e^{-x}+e^{-2x})\ln(1+e^x)-e^{-x}$; $-e^{-x}$ goes into $C_1e^{-x}$.

**Answer:** $y=C_1e^{-x}+C_2e^{-2x}+(e^{-x}+e^{-2x})\ln(1+e^{x})$.

**Check.** $y''+3y'+2y=(D+1)(D+2)y$. For $y_*=(e^{-x}+e^{-2x})L$, $L=\ln(1+e^x)$, $L'=\dfrac{e^x}{1+e^x}$: $w=y_*'+2y_*=e^{-x}L+(e^{-x}+e^{-2x})L'=e^{-x}L+e^{-x}$, then $w'+w=e^{-x}L'=\dfrac{1}{1+e^x}$. ✓
