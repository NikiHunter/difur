---
type: idz
id: idz-02
tags: [idz, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Assignment 02 — Separable equations

Languages: [[ИДЗ 02 — Уравнения с разделяющимися переменными|RU]] · **EN** · [[Tarea 02 — Ecuaciones de variables separables|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 2 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every answer is checked with sympy (`python3 scripts/check_solutions.py`). The task counts only with a check, which follows every answer.

**Task.** Solve the equations (the Cauchy problem where given).

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Separable equation, Separation of variables, Theorem on the integral of a separated equation.

## Variant 1

**Problem.** $(1+y^2)\,dx+(1+x^2)\,dy=0$.

**Solution.** Divide by $(1+x^2)(1+y^2)\neq0$: $\dfrac{dx}{1+x^2}+\dfrac{dy}{1+y^2}=0$, $\operatorname{arctg}x+\operatorname{arctg}y=C$. No solutions are lost.

**Answer:** $\operatorname{arctg}x+\operatorname{arctg}y=C$ (equivalently $x+y=C(1-xy)$).

**Check.** $d(\operatorname{arctg}x+\operatorname{arctg}y)=\dfrac{dx}{1+x^2}+\dfrac{dy}{1+y^2}=\dfrac{(1+y^2)\,dx+(1+x^2)\,dy}{(1+x^2)(1+y^2)}=0$ by the equation. ✓

## Variant 2

**Problem.** $(1+y^2)\,dx+xy\,dy=0$.

**Solution.** Divide by $x(1+y^2)$: $\dfrac{dx}{x}+\dfrac{y\,dy}{1+y^2}=0$, $\ln|x|+\dfrac12\ln(1+y^2)=c$, $x^2(1+y^2)=C$. We divided by $x$: $x=0$ is a solution ($dx=0$, $xy\,dy=0$); it is included for $C=0$.

**Answer:** $x^2(1+y^2)=C$ ($C\ge0$; for $C=0$ it is the line $x=0$).

**Check.** $d\bigl(x^2(1+y^2)\bigr)=2x(1+y^2)\,dx+2x^2y\,dy=2x\bigl[(1+y^2)\,dx+xy\,dy\bigr]=0$. ✓

## Variant 3

**Problem.** $y'\sin x-y\cos x=0$, $y(\pi/2)=1$.

**Solution.** $\dfrac{dy}{y}=\dfrac{\cos x}{\sin x}\,dx$, $\ln|y|=\ln|\sin x|+c$, $y=C\sin x$ ($y=0$ is included for $C=0$). $y(\pi/2)=C=1$.

**Answer:** $y=\sin x$.

**Check.** $y'\sin x-y\cos x=\cos x\sin x-\sin x\cos x=0$, $y(\pi/2)=1$. ✓

## Variant 4

**Problem.** $(1+y^2)\,dx=x\,dy$.

**Solution.** $\dfrac{dx}{x}=\dfrac{dy}{1+y^2}$, $\operatorname{arctg}y=\ln|x|+C$, $y=\operatorname{tg}\bigl(\ln|x|+C\bigr)$. We divided by $x$: $x=0$ is a solution ($dx=0$, $x\,dy=0$).

**Answer:** $y=\operatorname{tg}\bigl(\ln|x|+C\bigr)$; $x=0$.

**Check.** $y'=\dfrac{1}{x\cos^2(\ln|x|+C)}=\dfrac{1+y^2}{x}$, i.e. $x\,y'=1+y^2$. ✓

## Variant 5

**Problem.** $x\sqrt{1+y^2}+yy'\sqrt{1+x^2}=0$.

**Solution.** Divide by $\sqrt{1+x^2}\sqrt{1+y^2}>0$: $\dfrac{x\,dx}{\sqrt{1+x^2}}+\dfrac{y\,dy}{\sqrt{1+y^2}}=0$, $\sqrt{1+x^2}+\sqrt{1+y^2}=C$. No solutions are lost.

**Answer:** $\sqrt{1+x^2}+\sqrt{1+y^2}=C$.

**Check.** Differentiate: $\dfrac{x}{\sqrt{1+x^2}}+\dfrac{yy'}{\sqrt{1+y^2}}=0$; multiplying by $\sqrt{1+x^2}\sqrt{1+y^2}$ gives the equation. ✓

## Variant 6

**Problem.** $x\sqrt{1-y^2}\,dx+y\sqrt{1-x^2}\,dy=0$, $y(0)=1$.

**Solution.**
1. For $|x|<1$, $|y|<1$ divide by $\sqrt{1-x^2}\sqrt{1-y^2}$: $\dfrac{x\,dx}{\sqrt{1-x^2}}+\dfrac{y\,dy}{\sqrt{1-y^2}}=0$, $\sqrt{1-x^2}+\sqrt{1-y^2}=C$.
2. We divided by $\sqrt{1-y^2}$: $y=\pm1$ are solutions ($dy=0$, $x\cdot0\cdot dx=0$). We also divided by $\sqrt{1-x^2}$: the lines $x=\pm1$ are integral curves too ($dx=0$, $y\cdot0\cdot dy=0$).
3. The condition $y(0)=1$: in the general integral $1+0=C$, $C=1$: $\sqrt{1-y^2}=1-\sqrt{1-x^2}$, whence $y^2=x^2-1+2\sqrt{1-x^2}$. But the solution $y=1$ also passes through the point $(0,1)$.
4. Uniqueness fails: $f(x,y)=-\dfrac{x\sqrt{1-y^2}}{y\sqrt{1-x^2}}$ and $f'_y$ is unbounded as $y\to1$.

**Answer:** the Cauchy problem has (at least) two solutions: $y=1$ and $y=\sqrt{2\sqrt{1-x^2}+x^2-1}$ (the curve $\sqrt{1-x^2}+\sqrt{1-y^2}=1$); the general integral of the equation is $\sqrt{1-x^2}+\sqrt{1-y^2}=C$, the singular solutions are $y=\pm1$, and the lines $x=\pm1$ are solutions too.

**Check.** $y=1$: $x\cdot0+1\cdot\sqrt{1-x^2}\cdot0=0$. ✓ For the second curve $s=\sqrt{1-x^2}$, $y^2=2s+x^2-1$, $1-y^2=(1-s)^2$, $yy'=s'+x=x-\dfrac xs$, hence $y\sqrt{1-x^2}\,y'=s\Bigl(x-\dfrac xs\Bigr)=sx-x=-x(1-s)=-x\sqrt{1-y^2}$. ✓ $y(0)=1$. ✓

## Variant 7

**Problem.** $e^{-y}(1+y')=1$.

**Solution.** $1+y'=e^{y}$, $y'=e^{y}-1$. $y=0$ is a solution. Otherwise $\dfrac{dy}{e^{y}-1}=dx$; $\displaystyle\int\frac{dy}{e^y-1}=\int\frac{e^{-y}\,dy}{1-e^{-y}}=\ln\bigl|1-e^{-y}\bigr|$. So $\ln|1-e^{-y}|=x+c$, $1-e^{-y}=Ce^{x}$, $y=-\ln(1-Ce^{x})$; $y=0$ is included for $C=0$.

**Answer:** $y=-\ln\bigl(1-Ce^{x}\bigr)$.

**Check.** $y'=\dfrac{Ce^x}{1-Ce^x}$, $1+y'=\dfrac{1}{1-Ce^x}=e^{y}$, i.e. $e^{-y}(1+y')=1$. ✓

## Variant 8

**Problem.** $y\ln y\,dx+x\,dy=0$, $y(1)=1$.

**Solution.** $\dfrac{dx}{x}+\dfrac{dy}{y\ln y}=0$, $\ln|x|+\ln|\ln y|=c$, $x\ln y=C$, $y=e^{C/x}$. We divided by $\ln y$: $y=1$ is a solution (included for $C=0$). $y(1)=1$: $1\cdot\ln1=C$, $C=0$.

**Answer:** $y=1$ (the general solution is $y=e^{C/x}$).

**Check.** $y=1$: $1\cdot\ln1\,dx+x\cdot0=0$, $y(1)=1$. ✓ General: $y'=-\dfrac{C}{x^2}e^{C/x}$, $y\ln y+xy'=e^{C/x}\dfrac Cx-\dfrac Cx e^{C/x}=0$. ✓ The solution is unique: $f=-\dfrac{y\ln y}{x}$ is smooth near $(1,1)$.

## Variant 9

**Problem.** $y'=a^{x+y}$, $a>0$, $a\neq1$.

**Solution.** $a^{-y}\,dy=a^{x}\,dx$, $-\dfrac{a^{-y}}{\ln a}=\dfrac{a^{x}}{\ln a}-\dfrac{C}{\ln a}$, i.e. $a^{x}+a^{-y}=C$. No solutions are lost: $a^{y}\neq0$.

**Answer:** $a^{x}+a^{-y}=C$, i.e. $y=-\log_a\bigl(C-a^{x}\bigr)$.

**Check.** Differentiate $a^x+a^{-y}=C$: $a^x\ln a-a^{-y}\ln a\cdot y'=0$, $y'=a^{x+y}$. ✓

## Variant 10

**Problem.** $e^{y}(1+x^2)\,dy-2x(1+e^{y})\,dx=0$.

**Solution.** $\dfrac{e^{y}\,dy}{1+e^{y}}=\dfrac{2x\,dx}{1+x^2}$, $\ln(1+e^{y})=\ln(1+x^2)+\ln C$, $1+e^{y}=C(1+x^2)$. No solutions are lost.

**Answer:** $1+e^{y}=C(1+x^2)$, i.e. $y=\ln\bigl(C(1+x^2)-1\bigr)$.

**Check.** Differentiate: $e^{y}y'=2Cx=\dfrac{2x(1+e^{y})}{1+x^2}$, i.e. $e^{y}(1+x^2)y'=2x(1+e^{y})$. ✓
