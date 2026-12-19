---
type: filippov
id: filippov-05
tags: [filippov, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Filippov §5 — First-order linear equations

Languages: [[Филиппов §5 — Линейные уравнения первого порядка|RU]] · **EN** · [[Filippov §5 — Ecuaciones lineales de primer orden|ES]]

> [!info] Solutions by Claude — A. F. Filippov's problem book
> Problems 136–156, 161–172 and 178–184 from § 5 of A. F. Filippov's "Problems in Differential Equations" (exactly the ones in the list we received). The steps of the solutions link to the [[Filippov — theory|short theory]]; every answer is checked with sympy (`python3 scripts/check_solutions.py`).

Navigation: [[Filippov — contents|contents]] · [[Filippov — theory|theory]] · back: [[Filippov §4 — Homogeneous equations|§4]] · next: [[Filippov §6 — Exact equations and integrating factors|§6]]

**Solve equations 136–156.** Linear equations are solved by [[Filippov — theory#First-order linear equations|variation of the constant]]; in problems 145–150 the equation is linear in $x(y)$, in 151–156 these are [[Filippov — theory#Bernoulli equation|Bernoulli equations]].

## Problem 136

**Problem.** $xy'-2y=2x^4$.

**Solution.**
1. **Type:** [[Filippov — theory#First-order linear equations|linear]], $y'-\dfrac{2}{x}\,y=2x^3$.
2. **Homogeneous:** $\dfrac{dy}{y}=\dfrac{2\,dx}{x}$, $y=Cx^2$.
3. **Variation of the constant:** $C'x^2=2x^3$, $C'=2x$, $C=x^2+C_1$.

**Answer:** $y=x^4+Cx^2$.

**Check.** $xy'-2y=x(4x^3+2Cx)-2x^4-2Cx^2=2x^4$. ✓

## Problem 137

**Problem.** $(2x+1)\,y'=4x+2y$.

**Solution.**
1. **Type:** linear, $y'-\dfrac{2}{2x+1}\,y=\dfrac{4x}{2x+1}$.
2. **Homogeneous:** $\dfrac{dy}{y}=\dfrac{2\,dx}{2x+1}$, $y=C(2x+1)$.
3. **Variation:** $C'(2x+1)=\dfrac{4x}{2x+1}$, $C'=\dfrac{4x}{(2x+1)^2}=\dfrac{2}{2x+1}-\dfrac{2}{(2x+1)^2}$, $C=\ln|2x+1|+\dfrac{1}{2x+1}+C_1$.

**Answer:** $y=(2x+1)\ln|2x+1|+1+C(2x+1)$.

**Check.** $y'=2\ln|2x+1|+2+2C$; $(2x+1)y'=2(2x+1)\ln|2x+1|+2(2x+1)+2C(2x+1)$, while $4x+2y=4x+2(2x+1)\ln|2x+1|+2+2C(2x+1)$ — the same, because $2(2x+1)=4x+2$. ✓

## Problem 138

**Problem.** $y'+y\operatorname{tg}x=\sec x$.

**Solution.**
1. **Homogeneous:** $\dfrac{dy}{y}=-\operatorname{tg}x\,dx$, $y=C\cos x$.
2. **Variation:** $C'\cos x=\dfrac{1}{\cos x}$, $C'=\dfrac{1}{\cos^2x}$, $C=\operatorname{tg}x+C_1$.

**Answer:** $y=\sin x+C\cos x$.

**Check.** $y'+y\operatorname{tg}x=\cos x-C\sin x+\dfrac{\sin^2x}{\cos x}+C\sin x=\dfrac{\cos^2x+\sin^2x}{\cos x}=\sec x$. ✓

## Problem 139

**Problem.** $(xy+e^x)\,dx-x\,dy=0$.

**Solution.**
1. **Type:** $xy'=xy+e^x$, i.e. the linear equation $y'-y=\dfrac{e^x}{x}$.
2. **Homogeneous:** $y=Ce^{x}$.
3. **Variation:** $C'e^x=\dfrac{e^x}{x}$, $C=\ln|x|+C_1$.
4. **We divided by $x$:** the line $x=0$ is an integral curve ($dx=0$, $-x\,dy=0$).

**Answer:** $y=e^{x}\left(\ln|x|+C\right)$; $x=0$.

**Check.** $xy'=xe^x(\ln|x|+C)+e^x=xy+e^x$. ✓

## Problem 140

**Problem.** $x^2y'+xy+1=0$.

**Solution.**
1. **Type:** linear, $y'+\dfrac yx=-\dfrac{1}{x^2}$.
2. **Homogeneous:** $y=\dfrac Cx$.
3. **Variation:** $\dfrac{C'}{x}=-\dfrac1{x^2}$, $C'=-\dfrac1x$, $C=-\ln|x|+C_1$.

**Answer:** $y=\dfrac{C-\ln|x|}{x}$.

**Check.** $y'=\dfrac{-1-C+\ln|x|}{x^2}$; $x^2y'+xy+1=-1-C+\ln|x|+C-\ln|x|+1=0$. ✓

## Problem 141

**Problem.** $y=x(y'-x\cos x)$.

**Solution.**
1. **Type:** $xy'=y+x^2\cos x$, i.e. the linear equation $y'-\dfrac yx=x\cos x$.
2. **Homogeneous:** $y=Cx$.
3. **Variation:** $C'x=x\cos x$, $C=\sin x+C_1$.

**Answer:** $y=x(\sin x+C)$.

**Check.** $x(y'-x\cos x)=x(\sin x+C+x\cos x-x\cos x)=y$. ✓

## Problem 142

**Problem.** $2x(x^2+y)\,dx=dy$.

**Solution.**
1. **Type:** $y'=2x^3+2xy$, i.e. the linear equation $y'-2xy=2x^3$.
2. **Homogeneous:** $y=Ce^{x^2}$.
3. **Variation:** $C'e^{x^2}=2x^3$, $C'=2x^3e^{-x^2}$. With $t=x^2$: $\displaystyle\int2x^3e^{-x^2}dx=\int te^{-t}dt=-(t+1)e^{-t}$, i.e. $C=-(x^2+1)e^{-x^2}+C_1$.

**Answer:** $y=Ce^{x^2}-x^2-1$.

**Check.** $y'=2Cxe^{x^2}-2x$, $2x(x^2+y)=2x\left(Ce^{x^2}-1\right)=y'$. ✓

## Problem 143

**Problem.** $(xy'-1)\ln x=2y$.

**Solution.**
1. **Type:** $y'-\dfrac{2y}{x\ln x}=\dfrac1x$ — linear.
2. **Homogeneous:** $\dfrac{dy}{y}=\dfrac{2\,dx}{x\ln x}$, $\ln|y|=2\ln|\ln x|+c$, $y=C\ln^2x$.
3. **Variation:** $C'\ln^2x=\dfrac1x$, $C=-\dfrac{1}{\ln x}+C_1$.

**Answer:** $y=C\ln^2x-\ln x$.

**Check.** $xy'=2C\ln x-1$, $(xy'-1)\ln x=2C\ln^2x-2\ln x=2y$. ✓

## Problem 144

**Problem.** $xy'+(x+1)\,y=3x^2e^{-x}$.

**Solution.**
1. **Type:** linear, $y'+\left(1+\dfrac1x\right)y=3xe^{-x}$.
2. **Homogeneous:** $\ln|y|=-x-\ln|x|+c$, $y=\dfrac{Ce^{-x}}{x}$.
3. **Variation:** $\dfrac{C'e^{-x}}{x}=3xe^{-x}$, $C'=3x^2$, $C=x^3+C_1$.

**Answer:** $y=\dfrac{(x^3+C)\,e^{-x}}{x}$.

**Check.** $xy=(x^3+C)e^{-x}$, $(xy)'=3x^2e^{-x}-(x^3+C)e^{-x}$, i.e. $xy'+y=3x^2e^{-x}-xy$, $xy'+(x+1)y=3x^2e^{-x}$. ✓

## Problem 145

**Problem.** $(x+y^2)\,dy=y\,dx$.

**Solution.**
1. **Type:** nonlinear in $y(x)$, but [[Filippov — theory#First-order linear equations|linear in $x(y)$]]: $\dfrac{dx}{dy}=\dfrac{x+y^2}{y}=\dfrac xy+y$.
2. **Homogeneous:** $x=Cy$.
3. **Variation:** $C'y=y$, $C=y+C_1$.
4. **We divided by $y$:** $y=0$ is a solution ($dy=0$, $y\,dx=0$).

**Answer:** $x=y^2+Cy$; $y=0$.

**Check.** $x'_y=2y+C=\dfrac{y^2+Cy+y^2}{y}=\dfrac{x+y^2}{y}$. ✓ The same example — [[Test 1 — preparing for the retake#Example 3.2|test 1 retake guide, example 3.2]].

## Problem 146

**Problem.** $(2e^y-x)\,y'=1$.

**Solution.**
1. **Type:** linear in $x(y)$: $\dfrac{dx}{dy}=2e^y-x$, i.e. $x'+x=2e^{y}$.
2. **Homogeneous:** $x=Ce^{-y}$.
3. **Variation:** $C'e^{-y}=2e^{y}$, $C'=2e^{2y}$, $C=e^{2y}+C_1$.

**Answer:** $x=e^{y}+Ce^{-y}$.

**Check.** $x'_y=e^{y}-Ce^{-y}=2e^{y}-x$. ✓

## Problem 147

**Problem.** $(\sin^2y+x\operatorname{ctg}y)\,y'=1$.

**Solution.**
1. **Type:** linear in $x(y)$: $x'-x\operatorname{ctg}y=\sin^2y$.
2. **Homogeneous:** $\dfrac{dx}{x}=\operatorname{ctg}y\,dy$, $x=C\sin y$.
3. **Variation:** $C'\sin y=\sin^2y$, $C'=\sin y$, $C=-\cos y+C_1$.

**Answer:** $x=\sin y\,(C-\cos y)$.

**Check.** $x'_y=\cos y\,(C-\cos y)+\sin^2y$, while $x\operatorname{ctg}y+\sin^2y=\cos y\,(C-\cos y)+\sin^2y$. ✓

## Problem 148

**Problem.** $(2x+y)\,dy=y\,dx+4\ln y\,dy$.

**Solution.**
1. **Type:** linear in $x(y)$: $y\dfrac{dx}{dy}=2x+y-4\ln y$, i.e. $x'-\dfrac{2x}{y}=1-\dfrac{4\ln y}{y}$.
2. **Homogeneous:** $x=Cy^2$.
3. **Variation:** $C'y^2=1-\dfrac{4\ln y}{y}$, $C'=\dfrac1{y^2}-\dfrac{4\ln y}{y^3}$. By parts $\displaystyle\int\frac{4\ln y}{y^3}dy=-\frac{2\ln y}{y^2}-\frac{1}{y^2}$, so $C=-\dfrac1y+\dfrac{2\ln y}{y^2}+\dfrac1{y^2}+C_1$.
4. **Assemble the answer:** $x=C_1y^2-y+2\ln y+1$; we divided by $y$, but $y>0$ because of $\ln y$.

**Answer:** $x=Cy^2-y+2\ln y+1$.

**Check.** $x'_y=2Cy-1+\dfrac2y$, and $\dfrac{2x}{y}+1-\dfrac{4\ln y}{y}=2Cy-2+\dfrac{4\ln y}{y}+\dfrac2y+1-\dfrac{4\ln y}{y}=2Cy-1+\dfrac2y$. ✓ A similar equation — [[Test 1 — variant 3#Task 3|test 1, variant 3, task 3]] (with the opposite sign of $4\ln y\,dy$).

## Problem 149

**Problem.** $y'=\dfrac{y}{3x-y^2}$.

**Solution.**
1. **Type:** linear in $x(y)$: $\dfrac{dx}{dy}=\dfrac{3x-y^2}{y}=\dfrac{3x}{y}-y$.
2. **Homogeneous:** $x=Cy^3$.
3. **Variation:** $C'y^3=-y$, $C'=-\dfrac{1}{y^2}$, $C=\dfrac1y+C_1$.
4. **We divided by $y$:** $y=0$ is a solution.

**Answer:** $x=Cy^3+y^2$; $y=0$.

**Check.** $x'_y=3Cy^2+2y=\dfrac{3(Cy^3+y^2)-y^2}{y}=\dfrac{3x-y^2}{y}$. ✓

## Problem 150

**Problem.** $(1-2xy)\,y'=y(y-1)$.

**Solution.**
1. **Type:** linear in $x(y)$: $\dfrac{dx}{dy}=\dfrac{1-2xy}{y(y-1)}$, i.e. $x'+\dfrac{2x}{y-1}=\dfrac{1}{y(y-1)}$.
2. **Homogeneous:** $\dfrac{dx}{x}=-\dfrac{2\,dy}{y-1}$, $x=\dfrac{C}{(y-1)^2}$.
3. **Variation:** $\dfrac{C'}{(y-1)^2}=\dfrac{1}{y(y-1)}$, $C'=\dfrac{y-1}{y}=1-\dfrac1y$, $C=y-\ln|y|+C_1$.
4. **We divided by $y(y-1)$:** $y=0$ and $y=1$ are solutions ($y'=0$ and $y(y-1)=0$).

**Answer:** $x(y-1)^2=y-\ln|y|+C$; $y=0$; $y=1$.

**Check.** Differentiate in $y$: $x'(y-1)^2+2x(y-1)=1-\dfrac1y=\dfrac{y-1}{y}$, i.e. $x'=\dfrac{1-2xy}{y(y-1)}$. ✓

## Problem 151

**Problem.** $y'+2y=y^2e^x$.

**Solution.**
1. **Type:** a [[Filippov — theory#Bernoulli equation|Bernoulli equation]], $n=2$; $y=0$ is a solution.
2. **Substitution** $z=\dfrac1y$, $z'=-\dfrac{y'}{y^2}$: dividing by $y^2$, $\dfrac{y'}{y^2}+\dfrac2y=e^x$, i.e. $-z'+2z=e^x$, $z'-2z=-e^x$.
3. **Linear:** the homogeneous solution is $z=Ce^{2x}$; $C'e^{2x}=-e^x$, $C=e^{-x}+C_1$; $z=e^x+Ce^{2x}$.

**Answer:** $y=\dfrac{1}{e^x+Ce^{2x}}$; $y=0$.

**Check.** $z=\dfrac1y=e^x+Ce^{2x}$: $z'-2z=e^x+2Ce^{2x}-2e^x-2Ce^{2x}=-e^x$, which is equivalent to the equation for $y\neq0$. ✓

## Problem 152

**Problem.** $(x+1)(y'+y^2)=-y$.

**Solution.**
1. **Type:** $y'+\dfrac{y}{x+1}=-y^2$ — a Bernoulli equation, $n=2$; $y=0$ is a solution.
2. **Substitution** $z=\dfrac1y$: $-z'+\dfrac{z}{x+1}=-1$, i.e. $z'-\dfrac{z}{x+1}=1$.
3. **Linear:** $z=C(x+1)$; $C'(x+1)=1$, $C=\ln|x+1|+C_1$; $z=(x+1)\left(\ln|x+1|+C\right)$.
4. **The line $x=-1$** is an integral curve (in the form $(x+1)\,dy+\left((x+1)y^2+y\right)dx=0$, at $x=-1$ we have $dx=0$).

**Answer:** $y=\dfrac{1}{(x+1)\left(\ln|x+1|+C\right)}$; $y=0$; $x=-1$.

**Check.** $z'=\ln|x+1|+C+1=\dfrac{z}{x+1}+1$. ✓

## Problem 153

**Problem.** $y'=y^4\cos x+y\operatorname{tg}x$.

**Solution.**
1. **Type:** a Bernoulli equation, $n=4$; $y=0$ is a solution.
2. **Substitution** $z=y^{-3}$, $z'=-3y^{-4}y'$: $-\dfrac{z'}{3}=\cos x+z\operatorname{tg}x$, i.e. $z'+3z\operatorname{tg}x=-3\cos x$.
3. **Homogeneous:** $\dfrac{dz}{z}=-3\operatorname{tg}x\,dx$, $z=C\cos^3x$.
4. **Variation:** $C'\cos^3x=-3\cos x$, $C'=-\dfrac{3}{\cos^2x}$, $C=-3\operatorname{tg}x+C_1$.

**Answer:** $\dfrac{1}{y^3}=\cos^3x\,(C-3\operatorname{tg}x)$; $y=0$.

**Check.** $z=\cos^3x\,(C-3\operatorname{tg}x)=C\cos^3x-3\sin x\cos^2x$: $z'=-3C\cos^2x\sin x-3\cos^3x+6\sin^2x\cos x$, $3z\operatorname{tg}x=3C\cos^2x\sin x-9\sin^2x\cos x$; the sum is $-3\cos^3x-3\sin^2x\cos x=-3\cos x$. ✓ The same equation — [[Test 1 — demo version#Task 3|test 1 demo, task 3]].

## Problem 154

**Problem.** $xy^2y'=x^2+y^3$.

**Solution.**
1. **Type:** $y'-\dfrac yx=xy^{-2}$ — a Bernoulli equation, $n=-2$.
2. **Substitution** $z=y^3$, $z'=3y^2y'$: $\dfrac{xz'}{3}=x^2+z$, i.e. $z'-\dfrac{3z}{x}=3x$.
3. **Linear:** $z=Cx^3$; $C'x^3=3x$, $C=-\dfrac3x+C_1$; $z=Cx^3-3x^2$.
4. **The line $x=0$** is an integral curve ($dx=0$ in the form $xy^2\,dy-(x^2+y^3)\,dx=0$).

**Answer:** $y^3=Cx^3-3x^2$; $x=0$.

**Check.** $z=y^3$: $xz'=3Cx^3-6x^2=3x^2+3(Cx^3-3x^2)=3x^2+3z$, i.e. $xy^2y'=x^2+y^3$. ✓

## Problem 155

**Problem.** $xy\,dy=(y^2+x)\,dx$.

**Solution.**
1. **Type:** $y'=\dfrac yx+\dfrac1y$ — a Bernoulli equation, $n=-1$.
2. **Substitution** $z=y^2$, $z'=2yy'$: $z'=\dfrac{2z}{x}+2$.
3. **Linear:** $z=Cx^2$; $C'x^2=2$, $C=-\dfrac2x+C_1$; $z=Cx^2-2x$.
4. **The line $x=0$** is an integral curve.

**Answer:** $y^2=Cx^2-2x$; $x=0$.

**Check.** $2yy'=2Cx-2$, $xy\,y'=Cx^2-x=y^2+x$. ✓

## Problem 156

**Problem.** $xy'-2x^2\sqrt y=4y$.

**Solution.**
1. **Type:** $y'-\dfrac{4y}{x}=2x\sqrt y$ — a Bernoulli equation, $n=\dfrac12$; $y=0$ is a solution.
2. **Substitution** $z=\sqrt y$, $y'=2zz'$: $2zz'-\dfrac{4z^2}{x}=2xz$, i.e. $z'-\dfrac{2z}{x}=x$.
3. **Linear:** $z=Cx^2$; $C'x^2=x$, $C=\ln|x|+C_1$; $z=x^2\left(\ln|x|+C\right)$.
4. **Sign:** $z=\sqrt y\ge0$, so $\ln|x|+C\ge0$.

**Answer:** $y=x^4\left(\ln|x|+C\right)^2$ for $\ln|x|+C\ge0$; $y=0$.

**Check.** $z'=2x(\ln|x|+C)+x=\dfrac{2z}{x}+x$. ✓

## Problems 161–166: a change of variables or differentiation

**Using a change of variables or differentiation, reduce equations 161–166 to linear ones and solve them.**

## Problem 161

**Problem.** $x\,dx=(x^2-2y+1)\,dy$.

**Solution.**
1. **Substitution** $z=x^2$, $dz=2x\,dx$: $\dfrac{dz}{2}=(z-2y+1)\,dy$, i.e. $z'_y-2z=2-4y$ — [[Filippov — theory#First-order linear equations|linear]] in $z(y)$.
2. **Homogeneous:** $z=Ce^{2y}$.
3. **A particular solution** by trial $z=Ay+B$: $A-2Ay-2B=2-4y$, $A=2$, $B=0$.

**Answer:** $x^2=Ce^{2y}+2y$.

**Check.** $2x\,dx=(2Ce^{2y}+2)\,dy=2(x^2-2y+1)\,dy$. ✓

## Problem 162

**Problem.** $(x+1)(yy'-1)=y^2$.

**Solution.**
1. **Substitution** $z=y^2$, $z'=2yy'$: $(x+1)\left(\dfrac{z'}{2}-1\right)=z$, i.e. $z'-\dfrac{2z}{x+1}=2$.
2. **Homogeneous:** $z=C(x+1)^2$.
3. **Variation:** $C'(x+1)^2=2$, $C=-\dfrac{2}{x+1}+C_1$; $z=C(x+1)^2-2(x+1)$.
4. **The line $x=-1$** is an integral curve.

**Answer:** $y^2=C(x+1)^2-2(x+1)$; $x=-1$.

**Check.** $2yy'=2C(x+1)-2$, $(x+1)(yy'-1)=C(x+1)^2-2(x+1)=y^2$. ✓

## Problem 163

**Problem.** $x\left(e^y-y'\right)=2$.

**Solution.**
1. **Substitution** $z=e^{-y}$, $z'=-e^{-y}y'$: from $y'=e^y-\dfrac2x$ we get $z'=-1+\dfrac{2z}{x}$, i.e. $z'-\dfrac{2z}{x}=-1$.
2. **Homogeneous:** $z=Cx^2$.
3. **Variation:** $C'x^2=-1$, $C=\dfrac1x+C_1$; $z=Cx^2+x$.

**Answer:** $y=-\ln\left(Cx^2+x\right)$.

**Check.** $y'=-\dfrac{2Cx+1}{Cx^2+x}$, $e^y=\dfrac{1}{Cx^2+x}$, $x(e^y-y')=\dfrac{x(2Cx+2)}{Cx^2+x}=2$. ✓

## Problem 164

**Problem.** $(x^2-1)\,y'\sin y+2x\cos y=2x-2x^3$.

**Solution.**
1. **Substitution** $z=\cos y$, $z'=-y'\sin y$: $-(x^2-1)z'+2xz=2x-2x^3$, i.e. $z'-\dfrac{2x}{x^2-1}\,z=2x$.
2. **Homogeneous:** $\dfrac{dz}{z}=\dfrac{2x\,dx}{x^2-1}$, $z=C(x^2-1)$.
3. **Variation:** $C'(x^2-1)=2x$, $C=\ln|x^2-1|+C_1$.

**Answer:** $\cos y=(x^2-1)\left(\ln|x^2-1|+C\right)$.

**Check.** $z'=2x\left(\ln|x^2-1|+C\right)+2x=\dfrac{2xz}{x^2-1}+2x$. ✓

## Problem 165

**Problem.** $y(x)=\displaystyle\int_0^x y(t)\,dt+x+1$.

**Solution** ([[Filippov — theory#Integral equations|integral equations]]).
1. **Initial condition:** at $x=0$ the integral vanishes, $y(0)=1$.
2. **Differentiate:** $y'=y+1$.
3. **Solve:** $y+1=Ce^{x}$; $y(0)=C-1=1$, $C=2$.

**Answer:** $y=2e^{x}-1$.

**Check.** $\displaystyle\int_0^x(2e^t-1)\,dt+x+1=2e^x-2-x+x+1=2e^x-1$. ✓

## Problem 166

**Problem.** $\displaystyle\int_0^x(x-t)\,y(t)\,dt=2x+\int_0^x y(t)\,dt$.

**Solution.**
1. **Differentiate:** $\dfrac{d}{dx}\displaystyle\int_0^x(x-t)\,y(t)\,dt=\int_0^x y(t)\,dt$, so $\displaystyle\int_0^x y(t)\,dt=2+y(x)$.
2. **Initial condition:** at $x=0$: $0=2+y(0)$, $y(0)=-2$.
3. **Differentiate once more:** $y=y'$, $y=Ce^{x}$; $y(0)=-2$, $C=-2$.

**Answer:** $y=-2e^{x}$.

**Check.** $\displaystyle\int_0^x(x-t)(-2e^t)\,dt=-2(e^x-1-x)$ and $2x+\int_0^x(-2e^t)\,dt=2x-2e^x+2$ — the same. ✓

## Problems 167–171: Riccati equations

**In problems 167–171, find a particular solution by trial, reduce the given [[Filippov — theory#Riccati equation|Riccati equations]] to Bernoulli equations and solve them.**

## Problem 167

**Problem.** $x^2y'+xy+x^2y^2=4$.

**Solution.**
1. **A particular solution** of the form $y=\dfrac ax$: $-a+a+a^2=4$, $a=\pm2$. Take $y_1=\dfrac2x$.
2. **Substitution** $y=\dfrac2x+z$: $x^2z'+5xz+x^2z^2=0$, i.e. $z'+\dfrac{5z}{x}=-z^2$ — Bernoulli.
3. **Substitution** $w=\dfrac1z$: $w'-\dfrac{5w}{x}=1$; $w=Cx^5$, $C'x^5=1$, $C=-\dfrac{1}{4x^4}+C_1$, $w=C_1x^5-\dfrac x4$.
4. **Assemble:** $z=\dfrac{4}{4C_1x^5-x}$, i.e. $y=\dfrac2x+\dfrac{4}{Cx^5-x}$; $y_1$ ($z=0$) separately, and $y=-\dfrac2x$ is included for $C=0$.

**Answer:** $y=\dfrac2x+\dfrac{4}{Cx^5-x}$; $y=\dfrac2x$.

**Check.** $y=\dfrac2x$: $-2+2+4=4$. ✓ The general solution is checked with sympy by substitution. ✓

## Problem 168

**Problem.** $3y'+y^2+\dfrac{2}{x^2}=0$.

**Solution.**
1. **A particular solution** $y=\dfrac ax$: $-\dfrac{3a}{x^2}+\dfrac{a^2}{x^2}+\dfrac{2}{x^2}=0$, $a^2-3a+2=0$, $a=1$ or $a=2$. Take $y_1=\dfrac1x$.
2. **Substitution** $y=\dfrac1x+z$: $3z'+\dfrac{2z}{x}+z^2=0$ — Bernoulli.
3. **Substitution** $w=\dfrac1z$: $w'-\dfrac{2w}{3x}=\dfrac13$; $w=Cx^{2/3}$, $C'x^{2/3}=\dfrac13$, $C=x^{1/3}+C_1$, $w=x+Cx^{2/3}$.

**Answer:** $y=\dfrac1x+\dfrac{1}{x+Cx^{2/3}}$; $y=\dfrac1x$.

**Check.** $y=\dfrac1x$: $-\dfrac{3}{x^2}+\dfrac1{x^2}+\dfrac2{x^2}=0$. ✓ For $C=0$ we get the second particular solution $y=\dfrac2x$: $-\dfrac6{x^2}+\dfrac4{x^2}+\dfrac2{x^2}=0$. ✓

## Problem 169

**Problem.** $xy'-(2x+1)\,y+y^2=-x^2$.

**Solution.**
1. **A particular solution** $y=ax+b$: at $x^2$: $a^2-2a=-1$, $a=1$; at $x$: $-2b+2ab=0$; free term $b^2-b=0$. Both $y=x$ and $y=x+1$ fit. Take $y_1=x$.
2. **Substitution** $y=x+z$: $xz'-z+z^2=0$, i.e. $z'-\dfrac zx=-\dfrac{z^2}{x}$ — Bernoulli.
3. **Substitution** $w=\dfrac1z$: $w'+\dfrac wx=\dfrac1x$; $w=\dfrac Cx$, $C'=1$, $w=\dfrac{x+C}{x}$, $z=\dfrac{x}{x+C}$.

**Answer:** $y=x+\dfrac{x}{x+C}$; $y=x$.

**Check.** $y=x$: $x-2x^2-x+x^2=-x^2$. ✓ For $C=0$ we get $y=x+1$: $x-(2x+1)(x+1)+(x+1)^2=-x^2$. ✓

## Problem 170

**Problem.** $y'-2xy+y^2=5-x^2$.

**Solution.**
1. **A particular solution** $y=ax+b$: at $x^2$: $a^2-2a=-1$, $a=1$; at $x$: $2ab-2b=0$; free term $a+b^2=5$, $b=\pm2$. Take $y_1=x+2$.
2. **Substitution** $y=x+2+z$: $z'+4z+z^2=0$ — Bernoulli.
3. **Substitution** $w=\dfrac1z$: $w'-4w=1$, $w=Ce^{4x}-\dfrac14$, i.e. $z=\dfrac{4}{Ce^{4x}-1}$.

**Answer:** $y=x+2+\dfrac{4}{Ce^{4x}-1}$; $y=x+2$.

**Check.** $y=x+2$: $1-2x^2-4x+x^2+4x+4=5-x^2$. ✓ For $C=0$ we get $y=x-2$ — the second particular solution. ✓

## Problem 171

**Problem.** $y'+2ye^x-y^2=e^{2x}+e^x$.

**Solution.**
1. **A particular solution** $y=ae^x$: $ae^x+2ae^{2x}-a^2e^{2x}=e^{2x}+e^x$, $a=1$. Take $y_1=e^x$.
2. **Substitution** $y=e^x+z$: $z'-z^2=0$ — here the variables separate at once.
3. **Solve:** $\dfrac{dz}{z^2}=dx$, $-\dfrac1z=x-C$, $z=\dfrac{1}{C-x}$.

**Answer:** $y=e^{x}+\dfrac{1}{C-x}$; $y=e^{x}$.

**Check.** $y=e^x$: $e^x+2e^{2x}-e^{2x}=e^{2x}+e^x$. ✓ General: $z'=\dfrac1{(C-x)^2}=z^2$. ✓

## Problem 172

**Problem.** Find the trajectories orthogonal to the curves of the family $y^2=Ce^x+x+1$.

**Solution** ([[Filippov — theory#Orthogonal and isogonal trajectories|trajectories]]).
1. **Equation of the family:** $2yy'=Ce^x+1=(y^2-x-1)+1$, i.e. $y'=\dfrac{y^2-x}{2y}$.
2. **Trajectories:** $y'=-\dfrac{2y}{y^2-x}$, i.e. $\dfrac{dx}{dy}=-\dfrac{y^2-x}{2y}=\dfrac{x}{2y}-\dfrac y2$ — linear in $x(y)$.
3. **Homogeneous:** $x=C\sqrt{|y|}$; variation for $y>0$: $C'\sqrt y=-\dfrac y2$, $C=-\dfrac{y^{3/2}}{3}+C_1$.
4. **We divided by $y$:** $y=0$ is a trajectory too.

**Answer:** $x=C\sqrt{|y|}-\dfrac{y^2}{3}$; $y=0$.

**Check.** $x=C\sqrt y-\dfrac{y^2}3$: $x'_y=\dfrac{C}{2\sqrt y}-\dfrac{2y}{3}$, and $\dfrac{x}{2y}-\dfrac y2=\dfrac{C}{2\sqrt y}-\dfrac y6-\dfrac y2$ — the same. ✓

## Problems 178–184: behaviour of solutions

**In problems 181–183 the required solution is expressed by an integral with an infinite limit** ([[Filippov — theory#Conditions given by limits or boundedness|conditions given by limits]]).

## Problem 178

**Problem.** Find the solution of the equation $y'\sin2x=2(y+\cos x)$ that stays bounded as $x\to\dfrac\pi2$.

**Solution.**
1. **Type:** linear, $y'-\dfrac{2y}{\sin2x}=\dfrac{2\cos x}{\sin2x}=\dfrac{1}{\sin x}$.
2. **Homogeneous:** $\displaystyle\int\frac{2\,dx}{\sin2x}=\ln|\operatorname{tg}x|$, so $y=C\operatorname{tg}x$.
3. **Variation:** $C'\operatorname{tg}x=\dfrac1{\sin x}$, $C'=\dfrac{\cos x}{\sin^2x}$, $C=-\dfrac{1}{\sin x}+C_1$; $y=C\operatorname{tg}x-\dfrac{1}{\cos x}=\dfrac{C\sin x-1}{\cos x}$.
4. **Boundedness:** as $x\to\dfrac\pi2$ the denominator tends to $0$ and the numerator to $C-1$. The solution is bounded only for $C=1$, and then $\dfrac{\sin x-1}{\cos x}=-\dfrac{\cos x}{1+\sin x}\to0$.

**Answer:** $y=\dfrac{\sin x-1}{\cos x}=-\dfrac{\cos x}{1+\sin x}$.

**Check.** $y'=\dfrac{1-\sin x}{\cos^2x}=\dfrac{1}{1+\sin x}$; $y'\sin2x=\dfrac{2\sin x\cos x}{1+\sin x}$ and $2(y+\cos x)=2\cos x\left(1-\dfrac{1}{1+\sin x}\right)=\dfrac{2\sin x\cos x}{1+\sin x}$. ✓

## Problem 179

**Problem.** In the equation $xy'+ay=f(x)$ let $a=\text{const}>0$ and $f(x)\to b$ as $x\to0$. Show that only one solution of the equation stays bounded as $x\to0$, and find the limit of this solution as $x\to0$.

**Solution** (for $x>0$; for $x<0$ in the same way).
1. **Integrating factor** $x^{a-1}$: $(x^ay)'=x^{a-1}f(x)$.
2. **General solution:** the integral $\displaystyle\int_0^x t^{a-1}f(t)\,dt$ converges ($a>0$, $f$ is bounded near zero), so
$$y=Cx^{-a}+x^{-a}\int_0^x t^{a-1}f(t)\,dt.$$
3. **Boundedness:** the second term is bounded (see step 4), while $Cx^{-a}\to\infty$ for $C\neq0$. Only the solution with $C=0$ is bounded.
4. **Limit:** $x^{-a}\displaystyle\int_0^x t^{a-1}f(t)\,dt-\frac ba=x^{-a}\int_0^x t^{a-1}\bigl(f(t)-b\bigr)dt$, and in absolute value this is at most $\dfrac1a\sup\limits_{0<t<x}|f(t)-b|\to0$.

**Answer:** only the solution $y=x^{-a}\displaystyle\int_0^x t^{a-1}f(t)\,dt$ is bounded; its limit as $x\to0$ is $\dfrac ba$.

**Check.** Substituting this $y$ into the equation gives an identity (sympy, with an arbitrary $f$). Example $f=b+x$: $y=\dfrac ba+\dfrac{x}{a+1}\to\dfrac ba$. ✓

## Problem 180

**Problem.** In the equation of the previous problem let $a=\text{const}<0$ and $f(x)\to b$ as $x\to0$. Show that all solutions of this equation have the same finite limit as $x\to0$. Find this limit.

**Solution** (for $x>0$).
1. **General solution:** $y=x^{-a}\left(C+\displaystyle\int_{x_0}^x t^{a-1}f(t)\,dt\right)$, where now $x^{-a}=x^{|a|}\to0$.
2. **Split off $\dfrac ba$:** $\displaystyle\int_{x_0}^x t^{a-1}b\,dt=\frac ba(x^a-x_0^a)$, so $y=\dfrac ba+x^{-a}C'+x^{-a}\displaystyle\int_{x_0}^x t^{a-1}\bigl(f(t)-b\bigr)dt$ with a constant $C'$.
3. **Estimate:** $x^{-a}C'\to0$. For $\varepsilon>0$ choose $x_0$ such that $|f-b|<\varepsilon$ on $(0,x_0)$; then $\left|x^{-a}\displaystyle\int_x^{x_0}t^{a-1}(f-b)\,dt\right|\le\varepsilon\,x^{-a}\dfrac{x^{a}-x_0^{a}}{|a|}\le\dfrac{\varepsilon}{|a|}$.
4. **Conclusion:** $\varlimsup|y-\tfrac ba|\le\dfrac{\varepsilon}{|a|}$ for any $\varepsilon$, i.e. $y\to\dfrac ba$ — for all solutions.

**Answer:** all solutions tend to $\dfrac ba$ as $x\to0$.

**Check.** Example $f=b+x$: $y=Cx^{-a}+\dfrac ba+\dfrac{x}{a+1}$ is a solution for every $C$ (sympy), and for $a<0$, $y\to\dfrac ba$. ✓

## Problem 181

**Problem.** Show that the equation $\dfrac{dx}{dt}+x=f(t)$, where $|f(t)|\le M$ for $-\infty<t<+\infty$, has exactly one solution bounded for $-\infty<t<+\infty$. Find this solution. Show that it is periodic if the function $f(t)$ is periodic.

**Solution.**
1. **General solution:** $x(t)=e^{-t}\left(C+\displaystyle\int_0^t e^{s}f(s)\,ds\right)$.
2. **Candidate:** $x_*(t)=\displaystyle\int_{-\infty}^{t}e^{-(t-s)}f(s)\,ds=\int_0^{\infty}e^{-u}f(t-u)\,du$; the integral converges and $|x_*|\le M\displaystyle\int_0^\infty e^{-u}du=M$.
3. **It is a solution:** $x_*=e^{-t}\displaystyle\int_{-\infty}^t e^sf(s)\,ds$, $x_*'=-x_*+f(t)$.
4. **Uniqueness:** the difference of two solutions is $Ce^{-t}$, which is unbounded as $t\to-\infty$ if $C\neq0$.
5. **Periodicity:** if $f(t+T)=f(t)$, then $x_*(t+T)=\displaystyle\int_0^\infty e^{-u}f(t+T-u)\,du=x_*(t)$.

**Answer:** $x(t)=\displaystyle\int_{-\infty}^{t}e^{s-t}f(s)\,ds$; for a periodic $f$ it is periodic with the same period.

**Check.** Substitution into the equation gives an identity (sympy, with an arbitrary $f$). Example $f=\cos t$: $x_*=\dfrac{\cos t+\sin t}{2}$ — a bounded periodic solution. ✓

## Problem 182

**Problem.** Show that only one solution of the equation $xy'-(2x^2+1)\,y=x^2$ tends to a finite limit as $x\to+\infty$, and find this limit. Express this solution by an integral.

**Solution.**
1. **Type:** linear, $y'-\left(2x+\dfrac1x\right)y=x$.
2. **Homogeneous:** $\ln|y|=x^2+\ln|x|$, $y=Cxe^{x^2}$.
3. **Variation:** $C'xe^{x^2}=x$, $C'=e^{-x^2}$, so $y=xe^{x^2}\left(C-\displaystyle\int_x^{+\infty}e^{-t^2}dt\right)$.
4. **A finite limit** is possible only for $C=0$: otherwise $y\sim Cxe^{x^2}\to\infty$.
5. **Limit** for $C=0$: $\displaystyle\int_x^{+\infty}e^{-t^2}dt\sim\frac{e^{-x^2}}{2x}$ (L'Hôpital's rule), so $y\to-\dfrac12$.

**Answer:** $y=-xe^{x^2}\displaystyle\int_x^{+\infty}e^{-t^2}\,dt$; the limit is $-\dfrac12$.

**Check.** Substitution into the equation gives an identity, and $\lim\limits_{x\to+\infty}\left(-xe^{x^2}\dfrac{\sqrt\pi}{2}\operatorname{erfc}x\right)=-\dfrac12$ (sympy). ✓

## Problem 183

**Problem.** Find the periodic solution of the equation $y'=2y\cos^2x-\sin x$.

**Solution.**
1. **Type:** linear, $y'-p(x)\,y=-\sin x$, $p=2\cos^2x=1+\cos2x$, $P(x)=\displaystyle\int_0^x p=x+\dfrac{\sin2x}{2}$.
2. **General solution:** $y=e^{P(x)}\left(C-\displaystyle\int_0^x \sin t\,e^{-P(t)}dt\right)$. Since $e^{P(x)}\to\infty$ as $x\to+\infty$, only the solution with $C=\displaystyle\int_0^{\infty}\sin t\,e^{-P(t)}dt$ can be bounded ([[Filippov — theory#Conditions given by limits or boundedness|step 3]]):
$$y_*(x)=\int_x^{+\infty}e^{\,x-t+\frac{\sin2x-\sin2t}{2}}\sin t\,dt.$$
3. **Periodicity:** $P(t+2\pi)=P(t)+2\pi$; the substitution $t=s+2\pi$ shows that $y_*(x+2\pi)=y_*(x)$. Splitting the integral into pieces of length $2\pi$ also gives a one-period form: $y_*(x)=\dfrac{1}{1-e^{-2\pi}}\displaystyle\int_x^{x+2\pi}e^{\,x-t+\frac{\sin2x-\sin2t}{2}}\sin t\,dt$.
4. **Uniqueness:** any other solution differs by $Ce^{P(x)}$ with $C\neq0$, which is unbounded, hence not periodic.

**Answer:** $y=\displaystyle\int_x^{+\infty}e^{\,x-t+\frac{\sin2x-\sin2t}{2}}\sin t\,dt$ — the only periodic solution (with period $2\pi$).

**Check.** Both formulas — with the infinite limit and over one period — are checked with sympy by substitution into the equation. ✓

## Problem 184

**Problem.** In the equation $\dfrac{dx}{dt}+a(t)\,x=f(t)$ let $a(t)\ge c>0$ and $f(t)\to0$ as $t\to+\infty$. Prove that every solution of this equation tends to zero as $t\to+\infty$.

**Solution.**
1. **Formula:** with $A(t)=\displaystyle\int_{t_0}^t a(s)\,ds$ the solution is $x(t)=e^{-A(t)}\left(x(t_0)+\displaystyle\int_{t_0}^t e^{A(s)}f(s)\,ds\right)$, and $A(t)-A(s)\ge c\,(t-s)$.
2. **First term:** $|e^{-A(t)}x(t_0)|\le|x(t_0)|e^{-c(t-t_0)}\to0$.
3. **The integral:** for $\varepsilon>0$ choose $T$ such that $|f(s)|<\varepsilon c$ for $s\ge T$. Then $e^{-A(t)}\displaystyle\int_{t_0}^{T}e^{A(s)}f(s)\,ds\to0$ (a constant times $e^{-A(t)}$), and
$$\left|\int_T^t e^{A(s)-A(t)}f(s)\,ds\right|\le\varepsilon c\int_T^t e^{-c(t-s)}\,ds\le\varepsilon.$$
4. **Conclusion:** $\varlimsup|x(t)|\le\varepsilon$ for every $\varepsilon>0$, i.e. $x(t)\to0$.

**Answer:** proved.

**Check.** Example $a=2+\sin t\ge1$, $f=\dfrac{2+\sin t}{t+1}-\dfrac{1}{(t+1)^2}\to0$: the solutions $x=Ce^{\cos t-2t}+\dfrac1{t+1}\to0$ (checked with sympy). ✓
