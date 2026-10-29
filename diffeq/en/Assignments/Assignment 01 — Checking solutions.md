---
type: idz
id: idz-01
tags: [idz, added-by-claude, ode/first-order]
added_by: claude
status: checked-with-sympy
---
# Assignment 01 — Checking solutions

Languages: [[ИДЗ 01 — Проверка решений|RU]] · **EN** · [[Tarea 01 — Comprobación de soluciones|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 1 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every conclusion is checked with sympy (`python3 scripts/check_solutions.py`).

**Task.** Find out whether the given functions are solutions (or integrals) of the given differential equations.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Solution of an ODE on an interval, Integral of an equation in symmetric form, General integral.

How to check: substitute an explicit function $y=\varphi(x)$ into the equation; differentiate a relation $\Phi(x,y)=C$, express $y'$ and compare with the equation; check a parametric curve $x=x(t)$, $y=y(t)$ with $y'=\dfrac{y'_t}{x'_t}$.

## Variant 1

**Problem.** $xy'=2y$, $y=5x^2$.

$y'=10x$, $xy'=10x^2=2\cdot5x^2=2y$.

**Answer:** yes, $y=5x^2$ is a solution on the whole line.

## Variant 2

**Problem.** $(x+y)\,dx+x\,dy=0$, $y=\dfrac{C^2-x^2}{2x}$.

$y=\dfrac{C^2}{2x}-\dfrac x2$, $y'=-\dfrac{C^2}{2x^2}-\dfrac12$. The equation: $x+y+xy'=x+\dfrac{C^2}{2x}-\dfrac x2-\dfrac{C^2}{2x}-\dfrac x2=0$.

**Answer:** yes, a solution for $x\neq0$ (for every $C$).

## Variant 3

**Problem.** $xy\,dx+\sqrt{1-x^2}\,dy=0$, $y=Ce^{\sqrt{1-x^2}}$.

$y'=Ce^{\sqrt{1-x^2}}\cdot\dfrac{-x}{\sqrt{1-x^2}}$, hence $\sqrt{1-x^2}\,y'=-xy$, and $xy+\sqrt{1-x^2}\,y'=0$.

**Answer:** yes, a solution on the interval $-1<x<1$.

## Variant 4

**Problem.** $xy'-y+x\sqrt{x^2-y^2}=0$, $\arcsin\dfrac yx=C-x$.

Differentiate: $\dfrac{1}{\sqrt{1-y^2/x^2}}\cdot\dfrac{xy'-y}{x^2}=-1$. Since $\sqrt{1-\frac{y^2}{x^2}}=\dfrac{\sqrt{x^2-y^2}}{|x|}$, we get $xy'-y=-|x|\sqrt{x^2-y^2}$.

- For $x>0$ this is exactly the equation $xy'-y+x\sqrt{x^2-y^2}=0$.
- For $x<0$ we get $xy'-y-x\sqrt{x^2-y^2}=0$, a different equation.

**Answer:** yes, it is an integral of the equation in the domain $x>0$, $|y|<x$; for $x<0$ it is not.

## Variant 5

**Problem.** $(x+2y)\,y'=2x-y$, $x^2-xy+y^2=C^2$.

Differentiate: $2x-y-xy'+2yy'=0$, $y'=\dfrac{y-2x}{2y-x}$. From the equation, $y'=\dfrac{2x-y}{x+2y}$. These expressions agree only if $(y-2x)(x+2y)=(2x-y)(2y-x)$, i.e. $(2x-y)\cdot4y=0$, which is not an identity.

**Answer:** no, it is not an integral. (An integral of this equation is $x^2-xy-y^2=C$: $M=y-2x$, $N=x+2y$, $M'_y=N'_x=1$.)

## Variant 6

**Problem.** $(x-y+1)\,y'=1$, $y=x+Ce^{y}$.

Differentiate: $y'=1+Ce^{y}y'$, $y'(1-Ce^{y})=1$. But $Ce^{y}=y-x$, hence $1-Ce^{y}=x-y+1$, and $(x-y+1)\,y'=1$.

**Answer:** yes, it is an integral (the general integral $(y-x)e^{-y}=C$).

## Variant 7

**Problem.** $y-xy'=\dfrac{y'}{\sqrt{1+y'^2}}$, $y=Cx+\dfrac{C}{\sqrt{1+C^2}}$.

$y'=C$, $y-xy'=\dfrac{C}{\sqrt{1+C^2}}=\dfrac{y'}{\sqrt{1+y'^2}}$.

**Answer:** yes, a solution (the family of lines is the general solution of this Clairaut equation).

## Variant 8

**Problem.** $(1+xy)\,y'+y^2=0$, $x=te^{t}$, $y=e^{-t}$.

$x'_t=(1+t)e^{t}$, $y'_t=-e^{-t}$, $y'=\dfrac{y'_t}{x'_t}=-\dfrac{e^{-2t}}{1+t}$; $xy=t$. Then $(1+t)\cdot\Bigl(-\dfrac{e^{-2t}}{1+t}\Bigr)+e^{-2t}=0$.

**Answer:** yes, a solution (for $t\neq-1$, where $x'_t\neq0$).

## Variant 9

**Problem.** $(xy+1)\,dx-(x^2+1)\,dy=0$, $y=x+C\sqrt{1+x^2}$.

$y'=1+\dfrac{Cx}{\sqrt{1+x^2}}$, $(x^2+1)y'=x^2+1+Cx\sqrt{1+x^2}$, $xy+1=x^2+Cx\sqrt{1+x^2}+1$ are equal.

**Answer:** yes, a solution on the whole line.

## Variant 10

**Problem.** $xy'-y=xe^{x}$, $y=x\Bigl(1+\displaystyle\int\frac{e^{x}}{x}\,dx\Bigr)$.

Write $I(x)=\displaystyle\int\frac{e^x}{x}\,dx$, $I'=\dfrac{e^x}{x}$. Then $y'=1+I+x\cdot\dfrac{e^x}{x}=1+I+e^x$, and $xy'-y=x+xI+xe^x-x-xI=xe^x$.

**Answer:** yes, a solution for $x\neq0$ (the integral is not elementary, it is the exponential integral $\mathrm{Ei}\,x$, but the check does not need it).
