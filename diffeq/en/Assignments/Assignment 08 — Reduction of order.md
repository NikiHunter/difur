---
type: idz
id: idz-08
tags: [idz, added-by-claude, ode/higher-order]
added_by: claude
status: checked-with-sympy
---
# Assignment 08 — Reduction of order

Languages: [[ИДЗ 08 — Понижение порядка|RU]] · **EN** · [[Tarea 08 — Reducción del orden|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 8 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every answer is checked with sympy (`python3 scripts/check_solutions.py`). The task counts only with a check, which follows every answer.

**Task.** Solve the equations.

This topic is not in the lectures. Scheme:
- no $y$ (only $x$, $y'$, $y''$, …): $y'=p(x)$, $y''=p'$; if $y'$ is missing too, then $y''=z(x)$, and so on;
- no $x$: $y'=p(y)$, $y''=p\,\dfrac{dp}{dy}$;
- the equation is a total derivative: $\bigl(\Phi(x,y,y')\bigr)'=0\Rightarrow\Phi=C_1$.
Reducing the order loses the solutions we divided by ($p=0$, i.e. $y=C$, and the like).

## Variant 1

**Problem.** $x^2y''=y'^2$.

**Solution.** $y'=p(x)$: $x^2p'=p^2$. $p=0$ gives $y=C$. Otherwise $\dfrac{dp}{p^2}=\dfrac{dx}{x^2}$, $-\dfrac1p=-\dfrac1x-C_1$, $p=\dfrac{x}{1+C_1x}$. For $C_1=0$: $y=\dfrac{x^2}2+C_2$. For $C_1\neq0$: $\dfrac{x}{1+C_1x}=\dfrac1{C_1}-\dfrac{1}{C_1(1+C_1x)}$, $y=\dfrac{x}{C_1}-\dfrac{\ln|1+C_1x|}{C_1^2}+C_2$.

**Answer:** $y=\dfrac{x}{C_1}-\dfrac{\ln|1+C_1x|}{C_1^2}+C_2$; $y=\dfrac{x^2}{2}+C$; $y=C$.

**Check.** $y'=\dfrac1{C_1}-\dfrac{1}{C_1(1+C_1x)}=\dfrac{x}{1+C_1x}$, $y''=\dfrac{1}{(1+C_1x)^2}$, $x^2y''=\dfrac{x^2}{(1+C_1x)^2}=y'^2$. ✓ $y=\dfrac{x^2}2+C$: $x^2\cdot1=x^2$. ✓

## Variant 2

**Problem.** $y^3y''=1$.

**Solution.** No $x$: $y'=p(y)$, $y''=pp'$. $y^3pp'=1$, $p\,dp=\dfrac{dy}{y^3}$, $p^2=C_1-\dfrac1{y^2}$. Then $\dfrac{y\,dy}{\sqrt{C_1y^2-1}}=\pm dx$, $\dfrac{\sqrt{C_1y^2-1}}{C_1}=\pm(x+C_2)$, $C_1y^2-1=C_1^2(x+C_2)^2$.

**Answer:** $C_1y^2-1=(C_1x+C_2)^2$.

**Check.** Let $w=C_1x+C_2$, $y^2=\dfrac{1+w^2}{C_1}$. Then $yy'=w$; differentiating once more: $y'^2+yy''=C_1$, $yy''=C_1-\dfrac{w^2}{y^2}=\dfrac{C_1y^2-w^2}{y^2}=\dfrac1{y^2}$, i.e. $y^3y''=1$. ✓

## Variant 3

**Problem.** $y''=2yy'$.

**Solution.** Both sides are derivatives: $(y')'=(y^2)'$, hence $y'=y^2+C_1$.
- $C_1=a^2>0$: $\dfrac{dy}{y^2+a^2}=dx$, $\dfrac1a\operatorname{arctg}\dfrac ya=x+c$, $y=a\operatorname{tg}(ax+b)$.
- $C_1=-a^2<0$: $\dfrac{dy}{y^2-a^2}=dx$, $\dfrac1{2a}\ln\Bigl|\dfrac{y-a}{y+a}\Bigr|=x+c$, $y=a\,\dfrac{1+Ke^{2ax}}{1-Ke^{2ax}}$.
- $C_1=0$: $-\dfrac1y=x+C$.
- Dividing by $y^2+C_1$ loses the constants $y=C$; they are solutions too.

**Answer:** $y=C_1\operatorname{tg}(C_1x+C_2)$; $y=C_1\,\dfrac{1+C_2e^{2C_1x}}{1-C_2e^{2C_1x}}$; $y=-\dfrac{1}{x+C}$; $y=C$.

**Check.** It is enough to check $y'=y^2+K$: then $y''=2yy'$. For $y=C_1\operatorname{tg}(C_1x+C_2)$: $y'=C_1^2(1+\operatorname{tg}^2)=C_1^2+y^2$. ✓ For the second family with $E=C_2e^{2C_1x}$: $y'=\dfrac{4C_1^2E}{(1-E)^2}$ and $y^2-C_1^2=\dfrac{C_1^2\bigl[(1+E)^2-(1-E)^2\bigr]}{(1-E)^2}=\dfrac{4C_1^2E}{(1-E)^2}$. ✓ For $y=-\dfrac1{x+C}$: $y'=\dfrac1{(x+C)^2}=y^2$. ✓

## Variant 4

**Problem.** $y''(e^x+1)+y'=0$.

**Solution.** No $y$: $y'=p$, $\dfrac{dp}{p}=-\dfrac{dx}{e^x+1}$. $\displaystyle\int\frac{dx}{1+e^x}=\int\frac{e^{-x}\,dx}{e^{-x}+1}=-\ln(1+e^{-x})$, hence $\ln|p|=\ln(1+e^{-x})+c$, $p=C_1(1+e^{-x})$ ($p=0$ is included for $C_1=0$). $y=C_1(x-e^{-x})+C_2$.

**Answer:** $y=C_1(x-e^{-x})+C_2$.

**Check.** $y'=C_1(1+e^{-x})$, $y''=-C_1e^{-x}$; $-C_1e^{-x}(e^x+1)+C_1(1+e^{-x})=0$. ✓

## Variant 5

**Problem.** $yy''=y'^2-y'^3$.

**Solution.** No $x$: $y'=p(y)$, $ypp'=p^2-p^3$. $p=0$: $y=C$. Otherwise $yp'=p(1-p)$; $p=1$ gives $y=x+C$; for $p\neq0,1$: $\dfrac{dp}{p(1-p)}=\dfrac{dy}{y}$, $\dfrac{p}{1-p}=Ky$, $p=\dfrac{Ky}{1+Ky}$. Then $\dfrac{(1+Ky)\,dy}{Ky}=dx$, $\dfrac1K\ln|y|+y=x+C_2$. With $C_1=\dfrac1K$: $y+C_1\ln|y|=x+C_2$; the solution $y=x+C$ is included for $C_1=0$.

**Answer:** $y+C_1\ln|y|=x+C_2$; $y=C$.

**Check.** Differentiate: $y'\Bigl(1+\dfrac{C_1}{y}\Bigr)=1$, $y'=\dfrac{y}{y+C_1}$, $y''=\dfrac{C_1y'}{(y+C_1)^2}=\dfrac{C_1y}{(y+C_1)^3}$. Then $yy''=\dfrac{C_1y^2}{(y+C_1)^3}$ and $y'^2-y'^3=\dfrac{y^2(y+C_1)-y^3}{(y+C_1)^3}=\dfrac{C_1y^2}{(y+C_1)^3}$. ✓

## Variant 6

**Problem.** $2yy''=y^2+y'^2$.

**Solution.**
1. No $x$: $y'=p(y)$, $z=p^2$, $z'=2pp'$. The equation: $yz'=y^2+z$, i.e. $\Bigl(\dfrac zy\Bigr)'=1$, $z=y^2+C_1y$: $y'^2=y^2+C_1y$.
2. The substitution $y=\pm u^2$ makes the integration easy: then $4u'^2=u^2\pm C_1$, and after differentiating $u''=\dfrac u4$, $u=C_1e^{x/2}+C_2e^{-x/2}$ (substituting $y=\pm u^2$ directly into the original equation gives the same: $4u^3u''=u^4$).

**Answer:** $y=\pm\bigl(C_1e^{x/2}+C_2e^{-x/2}\bigr)^2$.

**Check.** $y=u^2$, $u''=\dfrac u4$: $y'=2uu'$, $y''=2u'^2+2uu''=2u'^2+\dfrac{u^2}2$; $2yy''=4u^2u'^2+u^4=y'^2+y^2$. ✓ For $y=-u^2$ all terms change sign together. ✓

## Variant 7

**Problem.** $y''^2+y'=xy''$.

**Solution.** No $y$: $y'=p(x)$: $p=xp'-p'^2$, a Clairaut equation for $p(x)$. The general solution is $p=C_1x-C_1^2$, $y=\dfrac{C_1x^2}{2}-C_1^2x+C_2$. Singular: $x-2p'=0$, $p'=\dfrac x2$, $p=\dfrac{x^2}{2}-\dfrac{x^2}{4}=\dfrac{x^2}{4}$, $y=\dfrac{x^3}{12}+C$.

**Answer:** $y=\dfrac{C_1x^2}{2}-C_1^2x+C_2$; $y=\dfrac{x^3}{12}+C$.

**Check.** $y'=C_1x-C_1^2$, $y''=C_1$: $C_1^2+C_1x-C_1^2=C_1x=xy''$. ✓ $y'=\dfrac{x^2}4$, $y''=\dfrac x2$: $\dfrac{x^2}4+\dfrac{x^2}4=x\cdot\dfrac x2$. ✓

## Variant 8

**Problem.** $xy'''=y''-xy''$.

**Solution.** $z=y''$: $xz'=z(1-x)$, $\dfrac{dz}{z}=\Bigl(\dfrac1x-1\Bigr)dx$, $z=C_1xe^{-x}$. Integrate: $y'=-C_1(x+1)e^{-x}+C_2$, $y=C_1(x+2)e^{-x}+C_2x+C_3$.

**Answer:** $y=C_1(x+2)e^{-x}+C_2x+C_3$.

**Check.** $y'=-C_1(x+1)e^{-x}+C_2$, $y''=C_1xe^{-x}$, $y'''=C_1(1-x)e^{-x}$; $xy'''=C_1x(1-x)e^{-x}=y''(1-x)$. ✓

## Variant 9

**Problem.** $y''=e^{y}$.

**Solution.** Multiply by $2y'$: $(y'^2)'=(2e^{y})'$, $y'^2=2e^{y}+C$. Separate the variables: $\dfrac{dy}{\sqrt{2e^y+C}}=\pm dx$ (for $C\neq0$ substitute $t=\sqrt{2e^y+C}$). Three cases:
- $C=0$: $e^{-y/2}\,dy=\pm\sqrt2\,dx$, $e^{-y/2}=\dfrac{x+C_2}{\sqrt2}$, $e^{y}=\dfrac{2}{(x+C_2)^2}$;
- $C=C_1^2>0$: $e^{y}=\dfrac{C_1^2}{2\operatorname{sh}^2\bigl(\frac{C_1x}{2}+C_2\bigr)}$;
- $C=-C_1^2<0$: $e^{y}=\dfrac{C_1^2}{2\cos^2\bigl(\frac{C_1x}{2}+C_2\bigr)}$.

**Answer:** $y=\ln\dfrac{C_1^2}{2\operatorname{sh}^2\bigl(\frac{C_1x}{2}+C_2\bigr)}$; $y=\ln\dfrac{C_1^2}{2\cos^2\bigl(\frac{C_1x}{2}+C_2\bigr)}$; $y=\ln\dfrac{2}{(x+C)^2}$.

**Check.** Let $s=\frac{C_1x}2+C_2$. First: $y'=-C_1\operatorname{cth}s$, $y''=\dfrac{C_1^2}{2\operatorname{sh}^2s}=e^{y}$. ✓ Second: $y'=C_1\operatorname{tg}s$, $y''=\dfrac{C_1^2}{2\cos^2s}=e^y$. ✓ Third: $y'=-\dfrac{2}{x+C}$, $y''=\dfrac{2}{(x+C)^2}=e^y$. ✓

## Variant 10

**Problem.** $2y'(y''+2)=xy''^2$.

**Solution.** No $y$: $y'=p$, $p'=q$: $p=\dfrac{xq^2}{2(q+2)}$, a Lagrange equation for $p(x)$ with $\varphi(q)=\dfrac{q^2}{2(q+2)}$. Differentiate with respect to $x$: $q=\varphi(q)+x\varphi'(q)\,q'$, where $q-\varphi(q)=\dfrac{q(q+4)}{2(q+2)}$, $\varphi'(q)=\dfrac{q(q+4)}{2(q+2)^2}$.
- $q=0$: $p=0$, $y=C$.
- $q=-4$: $p=\dfrac{16x}{-4}=-4x$, $y=-2x^2+C$.
- Otherwise $1=\dfrac{x}{q+2}\,\dfrac{dq}{dx}$, $q+2=C_1x$, $p=\dfrac{x(C_1x-2)^2}{2C_1x}=\dfrac{(C_1x-2)^2}{2C_1}$, $y=\dfrac{(C_1x-2)^3}{6C_1^2}+C_2$.

**Answer:** $y=\dfrac{(C_1x-2)^3}{6C_1^2}+C_2$; $y=-2x^2+C$; $y=C$.

**Check.** $y'=\dfrac{(C_1x-2)^2}{2C_1}$, $y''=C_1x-2$: $2y'(y''+2)=\dfrac{(C_1x-2)^2}{C_1}\cdot C_1x=x(C_1x-2)^2=xy''^2$. ✓ $y=-2x^2+C$: $2(-4x)(-4+2)=16x=x\cdot16$. ✓ $y=C$: $0=0$. ✓
