---
type: idz
id: idz-07
tags: [idz, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Assignment 07 — Lagrange and Clairaut equations

Languages: [[ИДЗ 07 — Уравнения Лагранжа и Клеро|RU]] · **EN** · [[Tarea 07 — Ecuaciones de Lagrange y Clairaut|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 7 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every answer is checked with sympy (`python3 scripts/check_solutions.py`): parametric curves by substituting $y'=\dfrac{y'_p}{x'_p}$. The task counts only with a check, which follows every answer.

**Task.** Solve the equations.

This topic is not in the lectures. Scheme. Write $y'=p$.
- **Lagrange** $y=x\varphi(p)+\psi(p)$: differentiate with respect to $x$, $p=\varphi(p)+\bigl(x\varphi'(p)+\psi'(p)\bigr)\dfrac{dp}{dx}$. This is a linear equation for $x(p)$; the answer is parametric: $x=x(p,C)$, $y=x\varphi(p)+\psi(p)$. The roots of $p=\varphi(p)$ give extra straight-line solutions $y=x\varphi(p_0)+\psi(p_0)$.
- **Clairaut** $y=xp+\psi(p)$: the general solution is $y=Cx+\psi(C)$; the singular solution comes from the system $y=xp+\psi(p)$, $x+\psi'(p)=0$ (the envelope of the lines).
- Checking a parametric answer: $\dfrac{dy}{dp}=p\,\dfrac{dx}{dp}$ (then $y'=p$), and the equation itself holds by the construction of $y$.

## Variant 1

**Problem.** $y=2xy'+\ln y'$.

**Solution.** $y=2xp+\ln p$ ($p>0$). Differentiate: $p=2p+\Bigl(2x+\dfrac1p\Bigr)\dfrac{dp}{dx}$, i.e. $\dfrac{dx}{dp}=-\dfrac{2x}{p}-\dfrac1{p^2}$. Homogeneous: $x=\dfrac{C}{p^2}$; variation: $\dfrac{C'}{p^2}=-\dfrac1{p^2}$, $C=C_1-p$. The only root of $p=2p$ is $p=0$, but $\ln0$ is undefined: there are no extra solutions.

**Answer:** $x=\dfrac{C}{p^2}-\dfrac1p$, $y=\dfrac{2C}{p}-2+\ln p$.

**Check.** $\dfrac{dx}{dp}=-\dfrac{2C}{p^3}+\dfrac1{p^2}$, $\dfrac{dy}{dp}=-\dfrac{2C}{p^2}+\dfrac1p=p\,\dfrac{dx}{dp}$; $2xp+\ln p=\dfrac{2C}p-2+\ln p=y$. ✓

## Variant 2

**Problem.** $y=x(1+y')+y'^2$.

**Solution.** $y=x(1+p)+p^2$. Differentiate: $p=1+p+(x+2p)\dfrac{dp}{dx}$, i.e. $\dfrac{dx}{dp}=-x-2p$. The linear equation $x'+x=-2p$: $x=Ce^{-p}-2p+2$. Then $y=(1+p)x+p^2=C(1+p)e^{-p}+2-p^2$. The equation $p=1+p$ has no roots.

**Answer:** $x=Ce^{-p}-2p+2$, $y=C(1+p)e^{-p}+2-p^2$.

**Check.** $\dfrac{dx}{dp}=-Ce^{-p}-2$, $\dfrac{dy}{dp}=-Cpe^{-p}-2p=p\,\dfrac{dx}{dp}$; $x(1+p)+p^2=C(1+p)e^{-p}+(2-2p)(1+p)+p^2=y$. ✓

## Variant 3

**Problem.** $y=2xy'+\sin y'$.

**Solution.** $y=2xp+\sin p$. Differentiate: $p=2p+(2x+\cos p)\dfrac{dp}{dx}$, i.e. $\dfrac{dx}{dp}=-\dfrac{2x}{p}-\dfrac{\cos p}{p}$. Homogeneous: $x=\dfrac C{p^2}$; variation: $C'=-p\cos p$, $C=C_1-p\sin p-\cos p$. The root of $p=2p$: $p=0$, the line $y=0$.

**Answer:** $x=\dfrac{C-p\sin p-\cos p}{p^2}$, $y=\dfrac{2(C-p\sin p-\cos p)}{p}+\sin p$; and also $y=0$.

**Check.** $y=2xp+\sin p$ by construction. Let $N=C-p\sin p-\cos p$, $N'=-p\cos p$; then $\dfrac{dx}{dp}=\dfrac{N'}{p^2}-\dfrac{2N}{p^3}=-\dfrac{\cos p}{p}-\dfrac{2x}{p}$, i.e. $2x+\cos p=-p\,\dfrac{dx}{dp}$, and $\dfrac{dy}{dp}=2x+2p\,\dfrac{dx}{dp}+\cos p=p\,\dfrac{dx}{dp}$. ✓ $y=0$: $0=0+\sin0$. ✓

## Variant 4

**Problem.** $y=xy'^2-\dfrac{1}{y'}$.

**Solution.** $y=xp^2-\dfrac1p$. Differentiate: $p=p^2+\Bigl(2xp+\dfrac1{p^2}\Bigr)\dfrac{dp}{dx}$, i.e. $\dfrac{dx}{dp}=\dfrac{2x}{1-p}+\dfrac{1}{p^3(1-p)}$. Homogeneous: $x=\dfrac{C}{(1-p)^2}$; variation: $C'=\dfrac{1-p}{p^3}=\dfrac1{p^3}-\dfrac1{p^2}$, $C=C_1-\dfrac1{2p^2}+\dfrac1p$. The root of $p=p^2$ with $p\neq0$: $p=1$, the line $y=x-1$.

**Answer:** $x=\dfrac{1}{(p-1)^2}\Bigl(C+\dfrac{2p-1}{2p^2}\Bigr)$, $y=xp^2-\dfrac1p$; and also $y=x-1$.

**Check.** From $x(1-p)^2=C+\dfrac1p-\dfrac1{2p^2}$: $\dfrac{dx}{dp}(1-p)^2-2x(1-p)=\dfrac{1-p}{p^3}$, i.e. $\bigl(\tfrac{dx}{dp}\bigr)(1-p)=2x+\dfrac1{p^3}$; then $\dfrac{dy}{dp}=p^2\dfrac{dx}{dp}+2xp+\dfrac1{p^2}=p^2\dfrac{dx}{dp}+p(1-p)\dfrac{dx}{dp}=p\,\dfrac{dx}{dp}$. ✓ $y=x-1$: $y'=1$, $x\cdot1-1=y$. ✓

## Variant 5

**Problem.** $y=\dfrac32xy'+e^{y'}$.

**Solution.** $y=\dfrac32xp+e^{p}$. Differentiate: $p=\dfrac32p+\Bigl(\dfrac32x+e^{p}\Bigr)\dfrac{dp}{dx}$, i.e. $\dfrac{dx}{dp}=-\dfrac{3x}{p}-\dfrac{2e^{p}}{p}$. Homogeneous: $x=\dfrac{C}{p^3}$; variation: $C'=-2p^2e^{p}$, $C=C_1-2e^{p}(p^2-2p+2)$. The root of $p=\tfrac32p$: $p=0$, the line $y=1$.

**Answer:** $x=\dfrac{C-2e^{p}(p^2-2p+2)}{p^3}$, $y=\dfrac32xp+e^{p}=\dfrac{3\bigl(C-2e^{p}(p^2-2p+2)\bigr)}{2p^2}+e^{p}$; and also $y=1$.

**Check.** $x$ satisfies $\dfrac{dx}{dp}=-\dfrac{3x+2e^p}{p}$ (because $(xp^3)'=-2p^2e^p$); then $\dfrac{dy}{dp}=\dfrac32x+\dfrac32p\dfrac{dx}{dp}+e^p=-\dfrac p2\dfrac{dx}{dp}+\dfrac32p\dfrac{dx}{dp}=p\,\dfrac{dx}{dp}$. ✓ $y=1$: $1=0+e^0$. ✓

## Variant 6

**Problem.** $y=xy'+\dfrac{a}{y'^2}$.

**Solution.** A Clairaut equation with $\psi(p)=\dfrac a{p^2}$. The general solution is $y=Cx+\dfrac{a}{C^2}$. Singular: $x+\psi'(p)=x-\dfrac{2a}{p^3}=0$, $p^3=\dfrac{2a}{x}$, $y=xp+\dfrac a{p^2}=\dfrac{3a}{p^2}$; eliminating $p$: $4y^3=27ax^2$.

**Answer:** $y=Cx+\dfrac{a}{C^2}$; the singular solution $4y^3=27ax^2$, i.e. $y=3a\Bigl(\dfrac{x}{2a}\Bigr)^{2/3}$.

**Check.** $y=Cx+\dfrac a{C^2}$: $y'=C$, $xy'+\dfrac a{y'^2}=y$. ✓ Singular: $y'=\Bigl(\dfrac{x}{2a}\Bigr)^{-1/3}$, $xy'+\dfrac{a}{y'^2}=2a\Bigl(\dfrac x{2a}\Bigr)^{2/3}+a\Bigl(\dfrac x{2a}\Bigr)^{2/3}=y$. ✓

## Variant 7

**Problem.** $y=xy'+y'^2$.

**Solution.** Clairaut with $\psi(p)=p^2$. The general solution is $y=Cx+C^2$. Singular: $x+2p=0$, $p=-\dfrac x2$, $y=-\dfrac{x^2}{2}+\dfrac{x^2}{4}=-\dfrac{x^2}{4}$.

**Answer:** $y=Cx+C^2$; the singular solution $y=-\dfrac{x^2}{4}$.

**Check.** $y'=C$: $xC+C^2=y$. ✓ $y=-\dfrac{x^2}4$: $y'=-\dfrac x2$, $xy'+y'^2=-\dfrac{x^2}{2}+\dfrac{x^2}{4}=y$. ✓

## Variant 8

**Problem.** $xy'^2-yy'-y'+1=0$.

**Solution.** For $p=0$ we get $1=0$, so $p\neq0$ and $y=xp-1+\dfrac1p$ is a Clairaut equation with $\psi(p)=\dfrac1p-1$. The general solution is $y=Cx-1+\dfrac1C$. Singular: $x-\dfrac1{p^2}=0$, $p=\pm\dfrac1{\sqrt x}$, $y=\pm2\sqrt x-1$.

**Answer:** $y=Cx-1+\dfrac1C$; the singular solution $(y+1)^2=4x$.

**Check.** $y'=C$: $xC^2-C\Bigl(Cx-1+\dfrac1C\Bigr)-C+1=0$. ✓ $y=2\sqrt x-1$: $y'=\dfrac1{\sqrt x}$, $1-\dfrac{2\sqrt x-1}{\sqrt x}-\dfrac1{\sqrt x}+1=0$. ✓ (The same for $y=-2\sqrt x-1$.)

## Variant 9

**Problem.** $y=xy'+a\sqrt{1+y'^2}$.

**Solution.** Clairaut with $\psi(p)=a\sqrt{1+p^2}$. The general solution is $y=Cx+a\sqrt{1+C^2}$. Singular: $x+\dfrac{ap}{\sqrt{1+p^2}}=0$, then $y=xp+a\sqrt{1+p^2}=\dfrac{a}{\sqrt{1+p^2}}$, and $x^2+y^2=a^2$.

**Answer:** $y=Cx+a\sqrt{1+C^2}$; the singular solution $x^2+y^2=a^2$ (the semicircle $y=\pm\sqrt{a^2-x^2}$ with the sign of $a$).

**Check.** $y'=C$: $y=xy'+a\sqrt{1+y'^2}$. ✓ For $a>0$, $y=\sqrt{a^2-x^2}$: $y'=-\dfrac{x}{\sqrt{a^2-x^2}}$, $\sqrt{1+y'^2}=\dfrac{a}{\sqrt{a^2-x^2}}$, $xy'+a\sqrt{1+y'^2}=\dfrac{a^2-x^2}{\sqrt{a^2-x^2}}=y$. ✓

## Variant 10

**Problem.** $x=\dfrac{y}{y'}+\dfrac{1}{y'^2}$.

**Solution.** Multiplying by $p$: $y=xp-\dfrac1p$, Clairaut with $\psi(p)=-\dfrac1p$. The general solution is $y=Cx-\dfrac1C$. Singular: $x+\dfrac{1}{p^2}=0$, $p=\pm\dfrac{1}{\sqrt{-x}}$, $y=xp-\dfrac1p=\mp2\sqrt{-x}$, i.e. $y^2=-4x$.

**Answer:** $y=Cx-\dfrac1C$; the singular solution $y^2=-4x$.

**Check.** $y'=C$: $\dfrac{Cx-1/C}{C}+\dfrac1{C^2}=x$. ✓ $y=2\sqrt{-x}$: $y'=-\dfrac{1}{\sqrt{-x}}$, $\dfrac{y}{y'}=2x$, $\dfrac1{y'^2}=-x$, the sum is $x$. ✓ (The same for $y=-2\sqrt{-x}$.)
