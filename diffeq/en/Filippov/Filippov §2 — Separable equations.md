---
type: filippov
id: filippov-02
tags: [filippov, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Filippov §2 — Separable equations

Languages: [[Филиппов §2 — Уравнения с разделяющимися переменными|RU]] · **EN** · [[Filippov §2 — Ecuaciones de variables separables|ES]]

> [!info] Solutions by Claude — A. F. Filippov's problem book
> Problems 51–68 from § 2 of A. F. Filippov's "Problems in Differential Equations". The steps of the solutions link to the [[Filippov — theory|short theory]]; every answer is checked with sympy by substituting it into the equation (`python3 scripts/check_solutions.py`).

Navigation: [[Filippov — contents|contents]] · [[Filippov — theory|theory]] · back: [[Filippov §1 — Isoclines|§1]] · next: [[Filippov §4 — Homogeneous equations|§4]]

**Solve equations 51–65.** The main method is [[Filippov — theory#Separable equations|separation of variables]]; after it we always check for [[Filippov — theory#Lost and singular solutions|lost solutions]].

## Problem 51

**Problem.** $xy\,dx+(x+1)\,dy=0$.

**Solution.**
1. **Type.** The coefficients are products of a function of $x$ and a function of $y$: a [[Filippov — theory#Separable equations|separable equation]].
2. **Separate** by dividing by $y(x+1)$: $\dfrac{x\,dx}{x+1}+\dfrac{dy}{y}=0$.
3. **Integrate.** Since $\dfrac{x}{x+1}=1-\dfrac1{x+1}$, we get $x-\ln|x+1|+\ln|y|=c$, $\ln|y|=\ln|x+1|-x+c$, $y=C(x+1)e^{-x}$.
4. **Lost solutions** ([[Filippov — theory#Lost and singular solutions|check]]): $y=0$ is included for $C=0$; the line $x=-1$ is an integral curve ($dx=0$ and $(x+1)\,dy=0$) not contained in the formula.

**Answer:** $y=C(x+1)e^{-x}$; $x=-1$.

**Check.** $y'=Ce^{-x}-C(x+1)e^{-x}=-Cxe^{-x}$; $xy+(x+1)y'=Cx(x+1)e^{-x}-Cx(x+1)e^{-x}=0$. ✓

## Problem 52

**Problem.** $\sqrt{y^2+1}\,dx=xy\,dy$.

**Solution.**
1. **Separate** by dividing by $x\sqrt{y^2+1}$: $\dfrac{dx}{x}=\dfrac{y\,dy}{\sqrt{y^2+1}}$.
2. **Integrate:** $\ln|x|=\sqrt{y^2+1}+C$.
3. **Lost solutions:** $\sqrt{y^2+1}\neq0$; the line $x=0$ is a solution ($dx=0$, $xy\,dy=0$).

**Answer:** $\ln|x|=\sqrt{y^2+1}+C$; $x=0$.

**Check.** $d\left(\ln|x|-\sqrt{y^2+1}\right)=\dfrac{dx}{x}-\dfrac{y\,dy}{\sqrt{y^2+1}}=\dfrac{\sqrt{y^2+1}\,dx-xy\,dy}{x\sqrt{y^2+1}}=0$ by the equation. ✓

## Problem 53

**Problem.** $(x^2-1)\,y'+2xy^2=0$; $y(0)=1$.

**Solution.**
1. **Separate** by dividing by $y^2(x^2-1)$: $\dfrac{dy}{y^2}=-\dfrac{2x\,dx}{x^2-1}$.
2. **Integrate:** $-\dfrac1y=-\ln|x^2-1|+c$, i.e. $\dfrac1y=\ln|x^2-1|+C$.
3. **Initial condition:** at $x=0$ we have $1=\ln1+C$, $C=1$. Near $x=0$, $|x^2-1|=1-x^2$.
4. **The lost** solution $y=0$ does not pass through the point $(0,1)$.
5. **Interval:** the solution exists while $1+\ln(1-x^2)>0$, i.e. for $|x|<\sqrt{1-e^{-1}}$.

**Answer:** $y=\dfrac{1}{1+\ln(1-x^2)}$, $|x|<\sqrt{1-e^{-1}}$.

**Check.** $y'=\dfrac{2x}{(1-x^2)\bigl(1+\ln(1-x^2)\bigr)^2}=\dfrac{2xy^2}{1-x^2}$, hence $(x^2-1)y'+2xy^2=-2xy^2+2xy^2=0$; $y(0)=1$. ✓

## Problem 54

**Problem.** $y'\operatorname{ctg}x+y=2$; $y(x)\to-1$ as $x\to0$.

**Solution.**
1. **Separate:** $y'\operatorname{ctg}x=2-y$, $\dfrac{dy}{2-y}=\operatorname{tg}x\,dx$.
2. **Integrate:** $-\ln|2-y|=-\ln|\cos x|+c$, $2-y=C\cos x$, $y=2-C\cos x$; the solution $y=2$ is included for $C=0$.
3. **Condition on the limit** ([[Filippov — theory#Conditions given by limits or boundedness|conditions given by limits]]): $y\to2-C$ as $x\to0$, and $2-C=-1$ gives $C=3$.

**Answer:** $y=2-3\cos x$.

**Check.** $y'=3\sin x$, $y'\operatorname{ctg}x+y=3\cos x+2-3\cos x=2$; $y\to2-3=-1$ as $x\to0$. ✓

## Problem 55

**Problem.** $y'=3\sqrt[3]{y^2}$; $y(2)=0$.

**Solution.**
1. **Separate** for $y\neq0$: $\dfrac{dy}{3\sqrt[3]{y^2}}=dx$, $\sqrt[3]{y}=x+C$, $y=(x+C)^3$.
2. **The lost solution** $y=0$ is [[Filippov — theory#Lost and singular solutions|singular]]: at each of its points $(c,0)$ it is touched by the cubic parabola $y=(x-c)^3$.
3. **Uniqueness fails** ([[Filippov — theory#Existence and uniqueness|theorem]]): $f=3\sqrt[3]{y^2}$, $f'_y=\dfrac{2}{\sqrt[3]{y}}$ is unbounded near $y=0$.
4. **Solutions of the Cauchy problem.** Through the point $(2,0)$ pass $y=(x-2)^3$, $y=0$ and composite solutions: for any $a\le2\le b$
$$y=\begin{cases}(x-a)^3, & x<a,\\ 0, & a\le x\le b,\\ (x-b)^3, & x>b\end{cases}$$
(and the variants without the left or the right cubic piece).

**Answer:** the Cauchy problem has infinitely many solutions: $y=(x-2)^3$, $y=0$ and the composite solutions above.

**Check.** $y=(x-c)^3$: $y'=3(x-c)^2=3\sqrt[3]{(x-c)^6}=3\sqrt[3]{y^2}$. ✓ The gluing is smooth: at the points $a$ and $b$ both pieces have $y=0$ and $y'=0$. ✓

## Problem 56

**Problem.** $xy'+y=y^2$; $y(1)=0{,}5$.

**Solution.**
1. **Separate:** $xy'=y^2-y$, $\dfrac{dy}{y(y-1)}=\dfrac{dx}{x}$.
2. **Integrate.** Since $\dfrac1{y(y-1)}=\dfrac1{y-1}-\dfrac1y$, we get $\ln\left|\dfrac{y-1}{y}\right|=\ln|x|+c$, $\dfrac{y-1}{y}=Cx$, $y=\dfrac{1}{1-Cx}$.
3. **Lost solutions:** $y=1$ is included for $C=0$, $y=0$ separately; neither passes through the point $(1;\,0{,}5)$.
4. **Initial condition:** $\dfrac1{1-C}=\dfrac12$, $C=-1$.

**Answer:** $y=\dfrac1{1+x}$.

**Check.** $y'=-\dfrac1{(1+x)^2}$, $xy'+y=\dfrac{-x+1+x}{(1+x)^2}=\dfrac1{(1+x)^2}=y^2$; $y(1)=\dfrac12$. ✓

## Problem 57

**Problem.** $2x^2yy'+y^2=2$.

**Solution.**
1. **Separate:** $2x^2yy'=2-y^2$, $\dfrac{2y\,dy}{2-y^2}=\dfrac{dx}{x^2}$.
2. **Integrate:** $-\ln|2-y^2|=-\dfrac1x+c$, $2-y^2=Ce^{1/x}$.
3. **Lost solutions:** $y=\pm\sqrt2$ are included for $C=0$; the line $x=0$ is an integral curve (in the form $2x^2y\,dy+(y^2-2)\,dx=0$, at $x=0$ we have $dx=0$).

**Answer:** $y^2=2-Ce^{1/x}$; $x=0$.

**Check.** $2yy'=-Ce^{1/x}\cdot\left(-\dfrac1{x^2}\right)=\dfrac{Ce^{1/x}}{x^2}=\dfrac{2-y^2}{x^2}$, i.e. $2x^2yy'+y^2=2$. ✓

## Problem 58

**Problem.** $y'-xy^2=2xy$.

**Solution.**
1. **Separate:** $y'=xy(y+2)$, $\dfrac{dy}{y(y+2)}=x\,dx$.
2. **Integrate.** Since $\dfrac1{y(y+2)}=\dfrac12\left(\dfrac1y-\dfrac1{y+2}\right)$, we get $\dfrac12\ln\left|\dfrac{y}{y+2}\right|=\dfrac{x^2}{2}+c$, $\dfrac{y+2}{y}=1+\dfrac2y=Ce^{-x^2}$, $y=\dfrac{2}{Ce^{-x^2}-1}$.
3. **Lost solutions:** $y=-2$ is included for $C=0$; $y=0$ separately.

**Answer:** $y=\dfrac{2}{Ce^{-x^2}-1}$; $y=0$.

**Check.** Let $w=Ce^{-x^2}-1$; then $y=\dfrac2w$, $w'=-2x(w+1)$, $y'=-\dfrac{2w'}{w^2}=\dfrac{4x(w+1)}{w^2}$, and $xy^2+2xy=\dfrac{4x}{w^2}+\dfrac{4x}{w}=\dfrac{4x(1+w)}{w^2}$. ✓

## Problem 59

**Problem.** $e^{-s}\left(1+\dfrac{ds}{dt}\right)=1$.

**Solution.**
1. **Express the derivative:** $1+\dfrac{ds}{dt}=e^{s}$, $\dfrac{ds}{dt}=e^{s}-1$ — the variables separate.
2. **Constant solution** $s=0$ (the root of $e^{s}-1=0$).
3. **Separate and integrate:** $\dfrac{ds}{e^{s}-1}=dt$, $\displaystyle\int\frac{ds}{e^s-1}=\int\frac{e^{-s}\,ds}{1-e^{-s}}=\ln\left|1-e^{-s}\right|$, hence $\ln|1-e^{-s}|=t+c$, $1-e^{-s}=Ce^{t}$.
4. **Explicit form:** $s=-\ln(1-Ce^{t})$; $s=0$ is included for $C=0$.

**Answer:** $s=-\ln\left(1-Ce^{t}\right)$.

**Check.** $\dfrac{ds}{dt}=\dfrac{Ce^t}{1-Ce^t}$, $1+\dfrac{ds}{dt}=\dfrac1{1-Ce^t}=e^{s}$. ✓ The same equation — [[Assignment 02 — Separable equations#Variant 7|assignment 2, variant 7]].

## Problem 60

**Problem.** $z'=10^{x+z}$.

**Solution.**
1. **Separate:** $z'=10^x\cdot10^z$, $10^{-z}\,dz=10^{x}\,dx$.
2. **Integrate:** $-\dfrac{10^{-z}}{\ln10}=\dfrac{10^{x}}{\ln10}-\dfrac{C}{\ln10}$, i.e. $10^{x}+10^{-z}=C$.
3. **Nothing is lost:** $10^{z}\neq0$.

**Answer:** $10^{x}+10^{-z}=C$, i.e. $z=-\lg\left(C-10^{x}\right)$.

**Check.** Differentiate $10^x+10^{-z}=C$: $10^x\ln10-10^{-z}\ln10\cdot z'=0$, $z'=10^{x+z}$. ✓ Compare [[Assignment 02 — Separable equations#Variant 9|assignment 2, variant 9]] (with $a^{x+y}$ there).

## Problem 61

**Problem.** $x\dfrac{dx}{dt}+t=1$.

**Solution.**
1. **The variables are already separated:** $x\,dx=(1-t)\,dt$.
2. **Integrate:** $\dfrac{x^2}{2}=t-\dfrac{t^2}2+c$, i.e. $x^2+(t-1)^2=C$.
3. **Nothing is lost:** we divided by nothing.

**Answer:** $x^2+(t-1)^2=C$ — circles centred at $(1,0)$ in the $(t,x)$ plane; $x=\pm\sqrt{C-(t-1)^2}$.

**Check.** $2x\dfrac{dx}{dt}+2(t-1)=0$, i.e. $x\dfrac{dx}{dt}+t=1$. ✓

## Problem 62

**Problem.** $y'=\cos(y-x)$.

**Solution.**
1. **Substitution** ([[Filippov — theory#Reduction to a separable equation by substitution|reduction by substitution]]): the right-hand side depends on $y-x$; $z=y-x$, $z'=y'-1=\cos z-1$.
2. **Constant solutions:** $\cos z=1$, $z=2\pi n$, i.e. $y=x+2\pi n$.
3. **Separate:** $\dfrac{dz}{1-\cos z}=-dx$; since $1-\cos z=2\sin^2\dfrac z2$ and $\displaystyle\int\frac{dz}{2\sin^2(z/2)}=-\operatorname{ctg}\frac z2$, we get $-\operatorname{ctg}\dfrac z2=-x+c$.
4. **Return to $y$:** $\operatorname{ctg}\dfrac{y-x}{2}=x+C$.

**Answer:** $\operatorname{ctg}\dfrac{y-x}{2}=x+C$; $y=x+2\pi n$, $n\in\mathbb Z$.

**Check.** From the answer $y=x+2\operatorname{arcctg}(x+C)$, $y'=1-\dfrac{2}{1+(x+C)^2}$, and $\cos(y-x)=\cos\left(2\operatorname{arcctg}(x+C)\right)=\dfrac{(x+C)^2-1}{(x+C)^2+1}=1-\dfrac{2}{1+(x+C)^2}$. ✓

## Problem 63

**Problem.** $y'-y=2x-3$.

**Solution.**
1. **Substitution:** $y'=y+2x-3$ is a function of $y+2x$; $z=y+2x-3$, $z'=y'+2=z+2$.
2. **Separate:** $\dfrac{dz}{z+2}=dx$, $\ln|z+2|=x+c$, $z+2=Ce^{x}$; the constant solution $z=-2$ is included for $C=0$.
3. **Return to $y$:** $y+2x-1=Ce^{x}$.

The equation is also [[Filippov — theory#First-order linear equations|linear]] — variation of the constant gives the same answer.

**Answer:** $y=Ce^{x}-2x+1$.

**Check.** $y'-y=Ce^x-2-Ce^x+2x-1=2x-3$. ✓

## Problem 64

**Problem.** $(x+2y)\,y'=1$; $y(0)=-1$.

**Solution.**
1. **Substitution** $z=x+2y$: $z'=1+2y'=1+\dfrac2z=\dfrac{z+2}{z}$.
2. **Constant solution** $z=-2$, i.e. $y=-\dfrac x2-1$.
3. **Separate:** $\dfrac{z\,dz}{z+2}=dx$; since $\dfrac{z}{z+2}=1-\dfrac{2}{z+2}$, we get $z-2\ln|z+2|=x+c$, i.e. $2y-2\ln|x+2y+2|=c$, or $(x+2y+2)\,e^{-y}=C$; the solution from step 2 is included for $C=0$.
4. **Initial condition:** at the point $(0,-1)$ we have $x+2y+2=0$ — it lies on the line from step 2. The function $f=\dfrac1{x+2y}$ is smooth near $(0,-1)$, so the solution of the Cauchy problem is [[Filippov — theory#Existence and uniqueness|unique]].

**Answer:** $y=-\dfrac x2-1$ (the general integral of the equation is $(x+2y+2)\,e^{-y}=C$).

**Check.** $y'=-\dfrac12$, $x+2y=-2$, $(x+2y)\,y'=1$; $y(0)=-1$. ✓ The same problem solved via $x(y)$ — [[Test 1 — variant 3#Task 1|test 1, variant 3, task 1]].

## Problem 65

**Problem.** $y'=\sqrt{4x+2y-1}$.

**Solution.**
1. **Substitution** $z=4x+2y-1$: $z'=4+2y'=4+2\sqrt z$.
2. **Nothing is lost:** $4+2\sqrt z>0$.
3. **Separate:** $\dfrac{dz}{4+2\sqrt z}=dx$. With $\sqrt z=w$, $dz=2w\,dw$: $\displaystyle\int\frac{2w\,dw}{4+2w}=\int\frac{w\,dw}{w+2}=w-2\ln(w+2)$.
4. **General integral:** $\sqrt z-2\ln(\sqrt z+2)=x+C$.

**Answer:** $\sqrt{4x+2y-1}-2\ln\left(\sqrt{4x+2y-1}+2\right)=x+C$.

**Check.** Let $w=\sqrt{4x+2y-1}$; then $ww'=2+y'$. From the answer $w'-\dfrac{2w'}{w+2}=1$, i.e. $ww'=w+2$. Hence $2+y'=w+2$ and $y'=w=\sqrt{4x+2y-1}$. ✓

**In problems 66–67, find the solutions of the equations that satisfy the given conditions as $x\to+\infty$** ([[Filippov — theory#Conditions given by limits or boundedness|conditions given by limits]]).

## Problem 66

**Problem.** $x^2y'-\cos2y=1$; $y(+\infty)=\dfrac{9\pi}{4}$.

**Solution.**
1. **Separate:** $x^2y'=1+\cos2y=2\cos^2y$, $\dfrac{dy}{2\cos^2y}=\dfrac{dx}{x^2}$.
2. **Integrate:** $\dfrac12\operatorname{tg}y=-\dfrac1x+c$, i.e. $\operatorname{tg}y=C-\dfrac2x$.
3. **The constant solutions** $y=\dfrac\pi2+\pi n$ ($\cos y=0$) do not satisfy the condition: $\dfrac{9\pi}{4}$ is not of this form.
4. **Condition as $x\to+\infty$:** $\operatorname{tg}y\to C$ and $\operatorname{tg}\dfrac{9\pi}{4}=1$, so $C=1$.
5. **Branch of the arctangent:** $y=\pi n+\operatorname{arctg}\left(1-\dfrac2x\right)\to\pi n+\dfrac\pi4$; the limit $\dfrac{9\pi}{4}$ requires $n=2$.

**Answer:** $y=2\pi+\operatorname{arctg}\left(1-\dfrac2x\right)$.

**Check.** $y'=\dfrac{2/x^2}{1+(1-2/x)^2}$; $1+\cos2y=\dfrac{2}{1+\operatorname{tg}^2y}=\dfrac{2}{1+(1-2/x)^2}=x^2y'$. ✓ Limit: $2\pi+\operatorname{arctg}1=\dfrac{9\pi}{4}$. ✓

## Problem 67

**Problem.** $3y^2y'+16x=2xy^3$; $y(x)$ is bounded as $x\to+\infty$.

**Solution.**
1. **Substitution** ([[Filippov — theory#Reduction to a separable equation by substitution|reduction by substitution]]): $3y^2y'=(y^3)'$, so with $z=y^3$ we get $z'+16x=2xz$, i.e. $z'=2x(z-8)$.
2. **Constant solution** $z=8$, i.e. $y=2$.
3. **Separate:** $\dfrac{dz}{z-8}=2x\,dx$, $z-8=Ce^{x^2}$, i.e. $y^3=8+Ce^{x^2}$.
4. **Boundedness:** for $C\neq0$, $|y|\to\infty$ as $x\to+\infty$; only the solution with $C=0$ is bounded.

**Answer:** $y=2$.

**Check.** $y=2$: $0+16x=2x\cdot8$. ✓ General solution: $3y^2y'=(y^3)'=2Cxe^{x^2}=2x(y^3-8)$. ✓

## Problem 68

**Problem.** Find the orthogonal trajectories of the following families of curves: a) $y=Cx^2$; b) $y=Ce^x$; c) $Cx^2+y^2=1$.

**Solution** ([[Filippov — theory#Orthogonal and isogonal trajectories|trajectories]]): write the equation of the family, replace $y'$ by $-\dfrac1{y'}$ and solve.

**a)**
1. $y'=2Cx$, $C=\dfrac{y}{x^2}$, the equation of the family is $y'=\dfrac{2y}{x}$.
2. Trajectories: $y'=-\dfrac{x}{2y}$, $2y\,dy=-x\,dx$, $y^2=-\dfrac{x^2}{2}+c$.

**b)**
1. $y'=Ce^x=y$.
2. Trajectories: $y'=-\dfrac1y$, $y\,dy=-dx$, $y^2=C-2x$.

**c)**
1. $2Cx+2yy'=0$, $C=\dfrac{1-y^2}{x^2}$, i.e. $\dfrac{1-y^2}{x}+yy'=0$, $y'=\dfrac{y^2-1}{xy}$.
2. Trajectories: $y'=\dfrac{xy}{1-y^2}$, $\dfrac{(1-y^2)\,dy}{y}=x\,dx$, $\ln|y|-\dfrac{y^2}{2}=\dfrac{x^2}{2}+c$.
3. We divided by $y$: $y=0$ is a trajectory too.

**Answer:** a) the ellipses $x^2+2y^2=C$; b) the parabolas $y^2=C-2x$; c) $x^2+y^2-\ln y^2=C$ and $y=0$.

**Check.** a) $d(x^2+2y^2)=0$ gives $y'=-\dfrac{x}{2y}$, and $-\dfrac{x}{2y}\cdot\dfrac{2y}{x}=-1$. ✓ b) $y^2=C-2x$: $2yy'=-2$, i.e. $y'=-\dfrac1y$, and $-\dfrac1y\cdot y=-1$. ✓ c) $d\left(x^2+y^2-\ln y^2\right)=2x\,dx+\left(2y-\dfrac2y\right)dy=0$, i.e. $y'=\dfrac{xy}{1-y^2}$, and $\dfrac{xy}{1-y^2}\cdot\dfrac{y^2-1}{xy}=-1$. ✓
