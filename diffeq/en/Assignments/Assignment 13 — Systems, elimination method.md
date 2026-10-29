---
type: idz
id: idz-13
tags: [idz, added-by-claude, ode/systems]
added_by: claude
status: checked-with-sympy
---
# Assignment 13 — Systems, elimination method

Languages: [[ИДЗ 13 — Системы, метод исключения|RU]] · **EN** · [[Tarea 13 — Sistemas, método de eliminación|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 13 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every answer is checked with sympy by substituting it into all equations of the system and into the initial conditions (`python3 scripts/check_solutions.py`). The task counts only with a check, which follows every answer.

**Task.** Solve the systems of differential equations by elimination.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Normal system, Linear system of ODEs, Reducing an ODE of order m to a normal system (elimination goes the other way). Scheme: from one equation express one unknown function through the other and its derivatives, substitute into the second equation and get one higher-order equation; after solving it, find the second function **without integrating** (otherwise extra constants appear). The number of arbitrary constants equals the order of the system.

## Variant 1

**Problem.** $\dfrac{dx}{dt}=-9y$, $\dfrac{dy}{dt}=x$.

**Solution.** $x''=-9y'=-9x$, $x=C_1\cos3t+C_2\sin3t$; $y=-\dfrac{x'}{9}=\dfrac{C_1\sin3t-C_2\cos3t}{3}$.

**Answer:** $x=C_1\cos3t+C_2\sin3t$, $y=\dfrac13\bigl(C_1\sin3t-C_2\cos3t\bigr)$.

**Check.** $x'=-3C_1\sin3t+3C_2\cos3t=-9y$; $y'=C_1\cos3t+C_2\sin3t=x$. ✓

## Variant 2

**Problem.** $\dfrac{dx}{dt}=y+t$, $\dfrac{dy}{dt}=x-t$.

**Solution.** $x''=y'+1=x-t+1$, i.e. $x''-x=1-t$; $x_*=t-1$. $x=C_1e^{t}+C_2e^{-t}+t-1$, $y=x'-t=C_1e^{t}-C_2e^{-t}+1-t$.

**Answer:** $x=C_1e^{t}+C_2e^{-t}+t-1$, $y=C_1e^{t}-C_2e^{-t}+1-t$.

**Check.** $x'=C_1e^t-C_2e^{-t}+1=y+t$; $y'=C_1e^t+C_2e^{-t}-1=x-t$. ✓

## Variant 3

**Problem.** $\dfrac{dx}{dt}+3x+4y=0$, $\dfrac{dy}{dt}+2x+5y=0$, $x(0)=1$, $y(0)=4$.

**Solution.** $y=-\dfrac{x'+3x}{4}$; substitute into the second equation: $-\dfrac{x''+3x'}{4}+2x-\dfrac{5(x'+3x)}{4}=0$, i.e. $x''+8x'+7x=0$, $x=C_1e^{-t}+C_2e^{-7t}$, $y=-\dfrac{C_1}{2}e^{-t}+C_2e^{-7t}$. The conditions: $C_1+C_2=1$, $-\dfrac{C_1}{2}+C_2=4$, whence $C_1=-2$, $C_2=3$.

**Answer:** $x=-2e^{-t}+3e^{-7t}$, $y=e^{-t}+3e^{-7t}$.

**Check.** $x'+3x+4y=(2-6+4)e^{-t}+(-21+9+12)e^{-7t}=0$; $y'+2x+5y=(-1-4+5)e^{-t}+(-21+6+15)e^{-7t}=0$; $x(0)=1$, $y(0)=4$. ✓

## Variant 4

**Problem.** $\dfrac{dx}{dt}=x+5y$, $\dfrac{dy}{dt}=-x-3y$, $x(0)=-2$, $y(0)=1$.

**Solution.** $y=\dfrac{x'-x}{5}$; $\dfrac{x''-x'}{5}=-x-\dfrac{3(x'-x)}{5}$, i.e. $x''+2x'+2x=0$, $x=e^{-t}(C_1\cos t+C_2\sin t)$, $y=\dfrac{e^{-t}}{5}\bigl((C_2-2C_1)\cos t-(C_1+2C_2)\sin t\bigr)$. The conditions: $C_1=-2$, $\dfrac{C_2+4}{5}=1$, $C_2=1$.

**Answer:** $x=e^{-t}(\sin t-2\cos t)$, $y=e^{-t}\cos t$.

**Check.** $x'=e^{-t}(3\cos t+\sin t)=x+5y$; $y'=-e^{-t}(\cos t+\sin t)=-x-3y$; $x(0)=-2$, $y(0)=1$. ✓

## Variant 5

**Problem.** $4\dfrac{dx}{dt}-\dfrac{dy}{dt}+3x=\sin t$, $\dfrac{dx}{dt}+y=\cos t$.

**Solution.** From the second equation $y=\cos t-x'$, $y'=-\sin t-x''$. The first: $4x'+\sin t+x''+3x=\sin t$, i.e. $x''+4x'+3x=0$, $x=C_1e^{-t}+C_2e^{-3t}$, $y=\cos t+C_1e^{-t}+3C_2e^{-3t}$.

**Answer:** $x=C_1e^{-t}+C_2e^{-3t}$, $y=\cos t+C_1e^{-t}+3C_2e^{-3t}$.

**Check.** $x'+y=-C_1e^{-t}-3C_2e^{-3t}+\cos t+C_1e^{-t}+3C_2e^{-3t}=\cos t$; $4x'-y'+3x=(-4+1+3)C_1e^{-t}+(-12+9+3)C_2e^{-3t}+\sin t=\sin t$. ✓

## Variant 6

**Problem.** $\dfrac{dx}{dt}=-y+z$, $\dfrac{dy}{dt}=z$, $\dfrac{dz}{dt}=-x+z$.

**Solution.** $z=y'$, and from the third equation $x=z-z'=y'-y''$. Then the first: $y''-y'''=-y+y'$, i.e. $y'''-y''+y'-y=0$, $(\lambda-1)(\lambda^2+1)=0$. $y=C_1e^{t}+C_2\cos t+C_3\sin t$, $z=y'$, $x=y'-y''$.

**Answer:** $x=(C_2+C_3)\cos t+(C_3-C_2)\sin t$, $y=C_1e^{t}+C_2\cos t+C_3\sin t$, $z=C_1e^{t}-C_2\sin t+C_3\cos t$.

**Check.** $x'=(C_3-C_2)\cos t-(C_2+C_3)\sin t=-y+z$; $y'=z$; $z'=C_1e^t-C_2\cos t-C_3\sin t=-x+z$. ✓

## Variant 7

**Problem.** $\dfrac{dx}{dt}=y+z$, $\dfrac{dy}{dt}=x+z$, $\dfrac{dz}{dt}=x+y$.

**Solution.** $x''=y'+z'=2x+(y+z)=2x+x'$, i.e. $x''-x'-2x=0$, $x=C_1e^{2t}+C_2e^{-t}$. Likewise $y$ and $z$ are combinations of $e^{2t}$, $e^{-t}$. The sum $s=x+y+z$ satisfies $s'=2s$, and the differences ($x-y$ and so on) satisfy $u'=-u$: so the coefficients of $e^{2t}$ are equal for all three functions, and the coefficients of $e^{-t}$ add up to zero.

**Answer:** $x=C_1e^{2t}+C_2e^{-t}$, $y=C_1e^{2t}+C_3e^{-t}$, $z=C_1e^{2t}-(C_2+C_3)e^{-t}$.

**Check.** $x'=2C_1e^{2t}-C_2e^{-t}=y+z$; $y'=2C_1e^{2t}-C_3e^{-t}=x+z$; $z'=2C_1e^{2t}+(C_2+C_3)e^{-t}=x+y$. ✓

## Variant 8

**Problem.** $\dfrac{d^2x}{dt^2}=y$, $\dfrac{d^2y}{dt^2}=x$.

**Solution.** $x^{IV}=y''=x$, $\lambda^4=1$: $x=C_1e^{t}+C_2e^{-t}+C_3\cos t+C_4\sin t$, $y=x''$.

**Answer:** $x=C_1e^{t}+C_2e^{-t}+C_3\cos t+C_4\sin t$, $y=C_1e^{t}+C_2e^{-t}-C_3\cos t-C_4\sin t$.

**Check.** $x''=y$ by construction; $y''=C_1e^t+C_2e^{-t}+C_3\cos t+C_4\sin t=x$. ✓

## Variant 9

**Problem.** $\dfrac{d^2x}{dt^2}+\dfrac{dy}{dt}+x=0$, $\dfrac{dx}{dt}+\dfrac{d^2y}{dt^2}=0$.

**Solution.** Differentiate the first equation: $x'''+y''+x'=0$; from the second $y''=-x'$, hence $x'''=0$, $x=C_1+C_2t+C_3t^2$. From the first $y'=-x''-x=-C_1-2C_3-C_2t-C_3t^2$, $y=C_4-(C_1+2C_3)t-\dfrac{C_2t^2}{2}-\dfrac{C_3t^3}{3}$. Four constants, the order of the system ($\det\begin{pmatrix}D^2+1&D\\D&D^2\end{pmatrix}=D^4$).

**Answer:** $x=C_1+C_2t+C_3t^2$, $y=C_4-(C_1+2C_3)t-\dfrac{C_2t^2}{2}-\dfrac{C_3t^3}{3}$.

**Check.** $x''+y'+x=2C_3-C_1-2C_3-C_2t-C_3t^2+C_1+C_2t+C_3t^2=0$; $x'+y''=C_2+2C_3t-C_2-2C_3t=0$. ✓

## Variant 10

**Problem.** $\dfrac{d^2x}{dt^2}=x^2+y$, $\dfrac{dy}{dt}=-2x\dfrac{dx}{dt}+x$, $x(0)=1$, $x'(0)=1$, $y(0)=0$.

**Solution.** From the first equation $y=x''-x^2$, $y'=x'''-2xx'$; the second gives $x'''-2xx'=-2xx'+x$, i.e. $x'''=x$. The initial conditions for $x$: $x(0)=1$, $x'(0)=1$, $x''(0)=x(0)^2+y(0)=1$. They are satisfied by $x=e^{t}$ (and the solution of the Cauchy problem for $x'''=x$ is unique). $y=x''-x^2=e^{t}-e^{2t}$.

**Answer:** $x=e^{t}$, $y=e^{t}-e^{2t}$.

**Check.** $x''=e^t=e^{2t}+(e^t-e^{2t})=x^2+y$; $y'=e^t-2e^{2t}=-2e^t\cdot e^t+e^t$; $x(0)=1$, $x'(0)=1$, $y(0)=0$. ✓
