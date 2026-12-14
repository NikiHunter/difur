---
type: idz
id: idz-05
tags: [idz, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Assignment 05 — Exact equations

Languages: [[ИДЗ 05 — Уравнения в полных дифференциалах|RU]] · **EN** · [[Tarea 05 — Ecuaciones exactas|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 5 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every answer is checked with sympy (`python3 scripts/check_solutions.py`): $u'_x=M$ and $u'_y=N$. The task counts only with a check, which follows every answer.

**Task.** Solve the equations.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Exact equation, Criterion for an exact equation, Solving an exact equation, Theorem on the integral of an exact equation. Scheme: $M\,dx+N\,dy=0$, check $M'_y=N'_x$; $u=\int M\,dx+\varphi(y)$, $\varphi$ from $u'_y=N$; the answer is $u(x,y)=C$. The check: find $u'_x$ and $u'_y$.

## Variant 1

**Problem.** $x(2x^2+y^2)+y(x^2+2y^2)\,y'=0$.

**Solution.** $M=2x^3+xy^2$, $N=x^2y+2y^3$; $M'_y=2xy=N'_x$. $u=\dfrac{x^4}{2}+\dfrac{x^2y^2}{2}+\varphi(y)$, $u'_y=x^2y+\varphi'=x^2y+2y^3$, $\varphi=\dfrac{y^4}{2}$.

**Answer:** $x^4+x^2y^2+y^4=C$.

**Check.** For $u=\frac12(x^4+x^2y^2+y^4)$: $u'_x=2x^3+xy^2=M$, $u'_y=x^2y+2y^3=N$. ✓

## Variant 2

**Problem.** $(3x^2+6xy^2)\,dx+(6x^2y+4y^3)\,dy=0$.

**Solution.** $M'_y=12xy=N'_x$. $u=x^3+3x^2y^2+\varphi(y)$, $u'_y=6x^2y+\varphi'=6x^2y+4y^3$, $\varphi=y^4$.

**Answer:** $x^3+3x^2y^2+y^4=C$.

**Check.** $u'_x=3x^2+6xy^2=M$, $u'_y=6x^2y+4y^3=N$. ✓

## Variant 3

**Problem.** $\left(\dfrac{x}{\sqrt{x^2+y^2}}+\dfrac1x+\dfrac1y\right)dx+\left(\dfrac{y}{\sqrt{x^2+y^2}}+\dfrac1y-\dfrac{x}{y^2}\right)dy=0$.

**Solution.** $M'_y=-\dfrac{xy}{(x^2+y^2)^{3/2}}-\dfrac{1}{y^2}=N'_x$. $u=\sqrt{x^2+y^2}+\ln|x|+\dfrac xy+\varphi(y)$, $u'_y=\dfrac{y}{\sqrt{x^2+y^2}}-\dfrac{x}{y^2}+\varphi'=N$, $\varphi'=\dfrac1y$, $\varphi=\ln|y|$.

**Answer:** $\sqrt{x^2+y^2}+\ln|xy|+\dfrac xy=C$.

**Check.** $u'_x=\dfrac{x}{\sqrt{x^2+y^2}}+\dfrac1x+\dfrac1y=M$, $u'_y=\dfrac{y}{\sqrt{x^2+y^2}}+\dfrac1y-\dfrac{x}{y^2}=N$. ✓

## Variant 4

**Problem.** $\left(3x^2\operatorname{tg}y-\dfrac{2y^3}{x^3}\right)dx+\left(\dfrac{x^3}{\cos^2y}+4y^3+\dfrac{3y^2}{x^2}\right)dy=0$.

**Solution.** $M'_y=\dfrac{3x^2}{\cos^2y}-\dfrac{6y^2}{x^3}=N'_x$. $u=x^3\operatorname{tg}y+\dfrac{y^3}{x^2}+\varphi(y)$, $u'_y=\dfrac{x^3}{\cos^2y}+\dfrac{3y^2}{x^2}+\varphi'=N$, $\varphi=y^4$.

**Answer:** $x^3\operatorname{tg}y+\dfrac{y^3}{x^2}+y^4=C$.

**Check.** $u'_x=3x^2\operatorname{tg}y-\dfrac{2y^3}{x^3}=M$, $u'_y=\dfrac{x^3}{\cos^2y}+\dfrac{3y^2}{x^2}+4y^3=N$. ✓

## Variant 5

**Problem.** $\left(2x+\dfrac{x^2+y^2}{x^2y}\right)dx=\dfrac{x^2+y^2}{xy^2}\,dy$.

**Solution.** Move everything to the left: $M=2x+\dfrac1y+\dfrac{y}{x^2}$, $N=-\dfrac{x}{y^2}-\dfrac1x$. $M'_y=-\dfrac1{y^2}+\dfrac1{x^2}=N'_x$. $u=x^2+\dfrac xy-\dfrac yx+\varphi(y)$, $u'_y=-\dfrac{x}{y^2}-\dfrac1x+\varphi'=N$, $\varphi=0$.

**Answer:** $x^2+\dfrac xy-\dfrac yx=C$.

**Check.** $u'_x=2x+\dfrac1y+\dfrac{y}{x^2}=2x+\dfrac{x^2+y^2}{x^2y}$, $u'_y=-\dfrac{x}{y^2}-\dfrac1x=-\dfrac{x^2+y^2}{xy^2}$. ✓

## Variant 6

**Problem.** $\left(\dfrac{\sin2x}{y}+x\right)dx+\left(y-\dfrac{\sin^2x}{y^2}\right)dy=0$.

**Solution.** $M'_y=-\dfrac{\sin2x}{y^2}$, $N'_x=-\dfrac{2\sin x\cos x}{y^2}=-\dfrac{\sin2x}{y^2}$. $u=\dfrac{\sin^2x}{y}+\dfrac{x^2}{2}+\varphi(y)$ (since $(\sin^2x)'=\sin2x$), $u'_y=-\dfrac{\sin^2x}{y^2}+\varphi'=N$, $\varphi=\dfrac{y^2}{2}$.

**Answer:** $\dfrac{\sin^2x}{y}+\dfrac{x^2+y^2}{2}=C$.

**Check.** $u'_x=\dfrac{\sin2x}{y}+x=M$, $u'_y=-\dfrac{\sin^2x}{y^2}+y=N$. ✓

## Variant 7

**Problem.** $(3x^2-2x-y)\,dx+(2y-x+3y^2)\,dy=0$.

**Solution.** $M'_y=-1=N'_x$. $u=x^3-x^2-xy+\varphi(y)$, $u'_y=-x+\varphi'=2y-x+3y^2$, $\varphi=y^2+y^3$.

**Answer:** $x^3-x^2-xy+y^2+y^3=C$.

**Check.** $u'_x=3x^2-2x-y=M$, $u'_y=-x+2y+3y^2=N$. ✓

## Variant 8

**Problem.** $\left(\dfrac{xy}{\sqrt{1+x^2}}+2xy-\dfrac yx\right)dx+\left(\sqrt{1+x^2}+x^2-\ln x\right)dy=0$.

**Solution.** $M'_y=\dfrac{x}{\sqrt{1+x^2}}+2x-\dfrac1x=N'_x$. It is easier to integrate $N$ in $y$: $u=y\bigl(\sqrt{1+x^2}+x^2-\ln x\bigr)+\varphi(x)$, $u'_x=y\Bigl(\dfrac{x}{\sqrt{1+x^2}}+2x-\dfrac1x\Bigr)+\varphi'=M$, $\varphi=0$.

**Answer:** $y\bigl(\sqrt{1+x^2}+x^2-\ln x\bigr)=C$.

**Check.** $u'_x=\dfrac{xy}{\sqrt{1+x^2}}+2xy-\dfrac yx=M$, $u'_y=\sqrt{1+x^2}+x^2-\ln x=N$. ✓

## Variant 9

**Problem.** $\dfrac{x\,dx+y\,dy}{\sqrt{x^2+y^2}}+\dfrac{x\,dy-y\,dx}{x^2}=0$.

**Solution.** $M=\dfrac{x}{\sqrt{x^2+y^2}}-\dfrac{y}{x^2}$, $N=\dfrac{y}{\sqrt{x^2+y^2}}+\dfrac1x$, $M'_y=-\dfrac{xy}{(x^2+y^2)^{3/2}}-\dfrac1{x^2}=N'_x$. It is quicker to notice that $\dfrac{x\,dx+y\,dy}{\sqrt{x^2+y^2}}=d\sqrt{x^2+y^2}$, $\dfrac{x\,dy-y\,dx}{x^2}=d\dfrac yx$.

**Answer:** $\sqrt{x^2+y^2}+\dfrac yx=C$.

**Check.** $u'_x=\dfrac{x}{\sqrt{x^2+y^2}}-\dfrac{y}{x^2}=M$, $u'_y=\dfrac{y}{\sqrt{x^2+y^2}}+\dfrac1x=N$. ✓

## Variant 10

**Problem.** $\left(\sin y+y\sin x+\dfrac1x\right)dx+\left(x\cos y-\cos x+\dfrac1y\right)dy=0$.

**Solution.** $M'_y=\cos y+\sin x=N'_x$. $u=x\sin y-y\cos x+\ln|x|+\varphi(y)$, $u'_y=x\cos y-\cos x+\varphi'=N$, $\varphi=\ln|y|$.

**Answer:** $x\sin y-y\cos x+\ln|xy|=C$.

**Check.** $u'_x=\sin y+y\sin x+\dfrac1x=M$, $u'_y=x\cos y-\cos x+\dfrac1y=N$. ✓
