---
type: filippov
id: filippov-06
tags: [filippov, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Filippov §6 — Exact equations and integrating factors

Languages: [[Филиппов §6 — Уравнения в полных дифференциалах|RU]] · **EN** · [[Filippov §6 — Ecuaciones exactas y factor integrante|ES]]

> [!info] Solutions by Claude — A. F. Filippov's problem book
> Problems 193–212 from § 6 of A. F. Filippov's "Problems in Differential Equations". The steps of the solutions link to the [[Filippov — theory|short theory]]; for every answer sympy checks that $\mu M=U'_x$ and $\mu N=U'_y$ (`python3 scripts/check_solutions.py`).

Navigation: [[Filippov — contents|contents]] · [[Filippov — theory|theory]] · back: [[Filippov §5 — First-order linear equations|§5]]

**Problems 193–194** are [[Filippov — theory#Exact equations|exact equations]].

## Problem 193

**Problem.** $3x^2(1+\ln y)\,dx=\left(2y-\dfrac{x^3}{y}\right)dy$.

**Solution.**
1. **The form** $M\,dx+N\,dy=0$: $M=3x^2(1+\ln y)$, $N=\dfrac{x^3}{y}-2y$.
2. **Criterion** ([[Filippov — theory#Exact equations|exact equation]]): $M'_y=\dfrac{3x^2}{y}=N'_x$ — the equation is exact.
3. **Find $U$:** $U=\displaystyle\int M\,dx=x^3(1+\ln y)+\varphi(y)$; $U'_y=\dfrac{x^3}{y}+\varphi'(y)=N$, so $\varphi'=-2y$, $\varphi=-y^2$.

**Answer:** $x^3(1+\ln y)-y^2=C$.

**Check.** $U'_x=3x^2(1+\ln y)=M$, $U'_y=\dfrac{x^3}{y}-2y=N$. ✓

## Problem 194

**Problem.** $\left(\dfrac{x}{\sin y}+2\right)dx+\dfrac{(x^2+1)\cos y}{\cos2y-1}\,dy=0$.

**Solution.**
1. **Simplify:** $\cos2y-1=-2\sin^2y$, so $N=-\dfrac{(x^2+1)\cos y}{2\sin^2y}$.
2. **Criterion:** $M'_y=-\dfrac{x\cos y}{\sin^2y}$, $N'_x=-\dfrac{2x\cos y}{2\sin^2y}$ — equal.
3. **Find $U$:** $U=\dfrac{x^2}{2\sin y}+2x+\varphi(y)$; $U'_y=-\dfrac{x^2\cos y}{2\sin^2y}+\varphi'=N$, so $\varphi'=-\dfrac{\cos y}{2\sin^2y}$, $\varphi=\dfrac{1}{2\sin y}$.

**Answer:** $\dfrac{x^2+1}{2\sin y}+2x=C$.

**Check.** $U'_x=\dfrac{x}{\sin y}+2=M$, $U'_y=-\dfrac{(x^2+1)\cos y}{2\sin^2y}=N$. ✓

**Solve equations 195–212 by finding an [[Filippov — theory#Integrating factor|integrating factor]] in some way or by a change of variables.** The [[Filippov — theory#Table of exact differentials|table of exact differentials]] helps.

## Problem 195

**Problem.** $(x^2+y^2+x)\,dx+y\,dy=0$.

**Solution.**
1. **A factor $\mu(x)$:** $\dfrac{M'_y-N'_x}{N}=\dfrac{2y-0}{y}=2$ depends on $x$ only (it is a constant), $\dfrac{\mu'}{\mu}=2$, $\mu=e^{2x}$.
2. **Or by grouping:** $(x^2+y^2)\,dx+\dfrac12\,d(x^2+y^2)=0$; divide by $x^2+y^2$: $dx+\dfrac12\,d\ln(x^2+y^2)=0$.
3. **Integrate:** $x+\dfrac12\ln(x^2+y^2)=c$, i.e. $(x^2+y^2)e^{2x}=C$.

**Answer:** $(x^2+y^2)\,e^{2x}=C$.

**Check.** $U=\dfrac{(x^2+y^2)e^{2x}}{2}$: $U'_x=e^{2x}(x^2+y^2+x)=\mu M$, $U'_y=ye^{2x}=\mu N$. ✓

## Problem 196

**Problem.** $(x^2+y^2+y)\,dx-x\,dy=0$.

**Solution.**
1. **Grouping:** $(x^2+y^2)\,dx+(y\,dx-x\,dy)=0$.
2. **The factor** $\mu=\dfrac{1}{x^2+y^2}$: $dx+\dfrac{y\,dx-x\,dy}{x^2+y^2}=0$, and by the [[Filippov — theory#Table of exact differentials|table]] $\dfrac{y\,dx-x\,dy}{x^2+y^2}=-d\left(\operatorname{arctg}\dfrac yx\right)$.
3. **Integrate:** $x-\operatorname{arctg}\dfrac yx=C$, i.e. $y=x\operatorname{tg}(x+C)$.
4. **Lost solutions:** $x^2+y^2=0$ is just a point; the line $x=0$ is an integral curve ($dx=0$, $-x\,dy=0$).

**Answer:** $y=x\operatorname{tg}(x+C)$; $x=0$.

**Check.** $y'=\operatorname{tg}(x+C)+\dfrac{x}{\cos^2(x+C)}$, $xy'=y+x^2\left(1+\operatorname{tg}^2(x+C)\right)=y+x^2+y^2$. ✓

## Problem 197

**Problem.** $y\,dy=(x\,dy+y\,dx)\sqrt{1+y^2}$.

**Solution.**
1. **Spot the differentials:** $x\,dy+y\,dx=d(xy)$, and $\dfrac{y\,dy}{\sqrt{1+y^2}}=d\sqrt{1+y^2}$.
2. **The factor** $\mu=\dfrac{1}{\sqrt{1+y^2}}$: $d\sqrt{1+y^2}=d(xy)$.
3. **Integrate:** $\sqrt{1+y^2}=xy+C$.

**Answer:** $\sqrt{1+y^2}=xy+C$.

**Check.** $d\left(\sqrt{1+y^2}-xy\right)=\dfrac{y\,dy}{\sqrt{1+y^2}}-x\,dy-y\,dx=\dfrac{y\,dy-(x\,dy+y\,dx)\sqrt{1+y^2}}{\sqrt{1+y^2}}=0$. ✓

## Problem 198

**Problem.** $xy^2(xy'+y)=1$.

**Solution.**
1. **Substitution** $u=xy$: $xy'+y=u'$, $xy^2=\dfrac{u^2}{x}$, so $\dfrac{u^2u'}{x}=1$.
2. **Separate:** $u^2\,du=x\,dx$, $\dfrac{u^3}{3}=\dfrac{x^2}{2}+c$.
3. **The factor** $\mu=x$ gives the same answer: $(x^2y^3-x)\,dx+x^3y^2\,dy=d\left(\dfrac{x^3y^3}{3}-\dfrac{x^2}{2}\right)$.

**Answer:** $2x^3y^3-3x^2=C$.

**Check.** Differentiate: $6x^2y^2(y+xy')-6x=0$, i.e. $xy^2(xy'+y)=1$. ✓ The same equation — [[Test 1 — variant 3#Task 4|test 1, variant 3, task 4]].

## Problem 199

**Problem.** $y^2\,dx-(xy+x^3)\,dy=0$.

**Solution.**
1. **Grouping:** $y\,(y\,dx-x\,dy)=x^3\,dy$; by the table $y\,dx-x\,dy=-x^2\,d\!\left(\dfrac yx\right)$.
2. **Substitute:** $-x^2y\,d\!\left(\dfrac yx\right)=x^3\,dy$, i.e. $-\dfrac yx\,d\!\left(\dfrac yx\right)=dy$ (we divided by $x^3$).
3. **Integrate:** $-\dfrac{y^2}{2x^2}=y+c$, i.e. $y^2+2x^2y=Cx^2$. The corresponding factor is $\mu=\dfrac{1}{x^3}$.
4. **Lost solutions:** the line $x=0$ is an integral curve; $y=0$ is included for $C=0$.

**Answer:** $y^2+2x^2y=Cx^2$; $x=0$.

**Check.** $U=-\dfrac{y^2}{2x^2}-y$: $U'_x=\dfrac{y^2}{x^3}=\mu M$, $U'_y=-\dfrac{y}{x^2}-1=-\dfrac{xy+x^3}{x^3}=\mu N$. ✓

## Problem 200

**Problem.** $\left(y-\dfrac1x\right)dx+\dfrac{dy}{y}=0$.

**Solution.**
1. **As a differential equation:** $y'=-y\left(y-\dfrac1x\right)=\dfrac yx-y^2$ — a [[Filippov — theory#Bernoulli equation|Bernoulli equation]], $n=2$.
2. **Substitution** $z=\dfrac1y$: $z'+\dfrac zx=1$; $z=\dfrac Cx$, $C'=x$, $z=\dfrac x2+\dfrac Cx$.
3. **Explicit form:** $y=\dfrac{2x}{x^2+C}$. The solution $y=0$ does not belong to the equation (it contains $\dfrac{dy}{y}$).
4. **The integrating factor** from the answer: $\dfrac xy-\dfrac{x^2}{2}=C$, whence $\mu=\dfrac xy$.

**Answer:** $y=\dfrac{2x}{x^2+C}$.

**Check.** $\mu M=x-\dfrac1y=U'_x$ and $\mu N=\dfrac{x}{y^2}=U'_y$ for $U=\dfrac{x^2}{2}-\dfrac xy$. ✓

## Problem 201

**Problem.** $(x^2+3\ln y)\,y\,dx=x\,dy$.

**Solution.**
1. **Substitution** $z=\ln y$, $z'=\dfrac{y'}{y}$: $xz'=x^2+3z$, i.e. $z'-\dfrac{3z}{x}=x$ — linear.
2. **Homogeneous:** $z=Cx^3$; variation: $C'x^3=x$, $C=-\dfrac1x+C_1$; $z=Cx^3-x^2$.
3. **The factor:** from $\dfrac{\ln y}{x^3}+\dfrac1x=C$ we get $\mu=\dfrac{1}{x^4y}$ (up to sign).

**Answer:** $\ln y=Cx^3-x^2$.

**Check.** $y=e^{Cx^3-x^2}$: $xy'=x(3Cx^2-2x)y=(3Cx^3-2x^2)y=(x^2+3\ln y)\,y$. ✓

## Problem 202

**Problem.** $y^2\,dx+(xy+\operatorname{tg}xy)\,dy=0$.

**Solution.**
1. **Substitution** $u=xy$, $du=x\,dy+y\,dx$: $y\,(y\,dx+x\,dy)+\operatorname{tg}u\,dy=0$, i.e. $y\,du+\operatorname{tg}u\,dy=0$.
2. **Separate:** $\dfrac{du}{\operatorname{tg}u}=-\dfrac{dy}{y}$, $\ln|\sin u|=-\ln|y|+c$, $y\sin u=C$.
3. **Lost solutions:** $\operatorname{tg}u=0$, i.e. $xy=\pi n$, and $y=0$ — included for $C=0$. The factor is $\mu=\cos xy$.

**Answer:** $y\sin xy=C$.

**Check.** $U=y\sin xy$: $U'_x=y^2\cos xy=\mu M$, $U'_y=\sin xy+xy\cos xy=\cos xy\,(\operatorname{tg}xy+xy)=\mu N$. ✓

## Problem 203

**Problem.** $y(x+y)\,dx+(xy+1)\,dy=0$.

**Solution.**
1. **A factor $\mu(y)$:** $M'_y=x+2y$, $N'_x=y$, $\dfrac{N'_x-M'_y}{M}=\dfrac{-(x+y)}{y(x+y)}=-\dfrac1y$ depends on $y$ only; $\dfrac{\mu'}{\mu}=-\dfrac1y$, $\mu=\dfrac1y$.
2. **Exact equation:** $(x+y)\,dx+\left(x+\dfrac1y\right)dy=0$; $U=\dfrac{x^2}{2}+xy+\varphi(y)$, $U'_y=x+\varphi'=x+\dfrac1y$, $\varphi=\ln|y|$.
3. **Lost solutions:** we multiplied by $\dfrac1y$ — check $y=0$: $dy=0$ and $M=0$, a solution.

**Answer:** $\dfrac{x^2}{2}+xy+\ln|y|=C$; $y=0$.

**Check.** $U'_x=x+y=\mu M$, $U'_y=x+\dfrac1y=\mu N$. ✓

## Problem 204

**Problem.** $y(y^2+1)\,dx+x(y^2-x+1)\,dy=0$.

**Solution.**
1. **Grouping:** $(y^2+1)(y\,dx+x\,dy)-x^2\,dy=0$, i.e. $(y^2+1)\,d(xy)=x^2\,dy$.
2. **The factor** $\mu=\dfrac{1}{x^2y^2(y^2+1)}$: $\dfrac{d(xy)}{(xy)^2}=\dfrac{dy}{y^2(1+y^2)}=\left(\dfrac1{y^2}-\dfrac{1}{1+y^2}\right)dy$.
3. **Integrate:** $-\dfrac1{xy}=-\dfrac1y-\operatorname{arctg}y+c$, i.e. $\dfrac1y-\dfrac{1}{xy}+\operatorname{arctg}y=C$.
4. **Lost solutions:** $x=0$ ($dx=0$, $N=0$) and $y=0$ ($dy=0$, $M=0$) are solutions.

**Answer:** $\dfrac{x-1}{xy}+\operatorname{arctg}y=C$; $x=0$; $y=0$.

**Check.** $U=\dfrac{x-1}{xy}+\operatorname{arctg}y$: $U'_x=\dfrac{1}{x^2y}=\mu M$, $U'_y=-\dfrac{x-1}{xy^2}+\dfrac{1}{1+y^2}=\mu N$ (checked with sympy). ✓

## Problem 205

**Problem.** $(x^2+2x+y)\,dx=(x-3x^2y)\,dy$.

**Solution.**
1. **The form:** $M=x^2+2x+y$, $N=3x^2y-x$; $M'_y=1$, $N'_x=6xy-1$.
2. **A factor $\mu(x)$:** $\dfrac{M'_y-N'_x}{N}=\dfrac{2-6xy}{x(3xy-1)}=-\dfrac2x$, $\mu=\dfrac{1}{x^2}$.
3. **Exact equation:** $\left(1+\dfrac2x+\dfrac{y}{x^2}\right)dx+\left(3y-\dfrac1x\right)dy=0$; $U=x+2\ln|x|-\dfrac yx+\varphi(y)$, $\varphi'=3y$, $\varphi=\dfrac{3y^2}{2}$.
4. **Lost solutions:** the line $x=0$ is a solution ($dx=0$, $N(0,y)=0$).

**Answer:** $x+2\ln|x|-\dfrac yx+\dfrac{3y^2}{2}=C$; $x=0$.

**Check.** $U'_x=1+\dfrac2x+\dfrac{y}{x^2}=\mu M$, $U'_y=-\dfrac1x+3y=\mu N$. ✓

## Problem 206

**Problem.** $y\,dx-x\,dy=2x^3\operatorname{tg}\dfrac yx\,dx$.

**Solution.**
1. **Spot the differential:** $y\,dx-x\,dy=-x^2\,d\!\left(\dfrac yx\right)$, so with $u=\dfrac yx$: $-x^2\,du=2x^3\operatorname{tg}u\,dx$.
2. **Separate:** $\dfrac{du}{\operatorname{tg}u}=-2x\,dx$, $\ln|\sin u|=-x^2+c$, $\sin u=Ce^{-x^2}$.
3. **Lost solutions:** $\operatorname{tg}u=0$ gives the solutions $y=\pi nx$, included for $C=0$. The factor is $\mu=-\dfrac{e^{x^2}\cos(y/x)}{x^2}$.

**Answer:** $\sin\dfrac yx=Ce^{-x^2}$.

**Check.** $y=x\arcsin\left(Ce^{-x^2}\right)$ is substituted with sympy, and $U=e^{x^2}\sin\dfrac yx$ gives $U'_x=\mu M$, $U'_y=\mu N$. ✓

## Problem 207

**Problem.** $y^2\,dx+(e^x-y)\,dy=0$.

**Solution.**
1. **The function $x(y)$:** $\dfrac{dx}{dy}=\dfrac{y-e^x}{y^2}$; substitution $z=e^{-x}$, $z'=-e^{-x}x'$: $z'=\dfrac{1-yz}{y^2}$, i.e. $z'+\dfrac zy=\dfrac{1}{y^2}$ — linear.
2. **Solve:** $z=\dfrac Cy$, $C'=\dfrac1y$, $C=\ln|y|+C_1$; $e^{-x}=\dfrac{\ln|y|+C}{y}$.
3. **The factor:** from $ye^{-x}-\ln|y|=C$ we get $\mu=\dfrac{e^{-x}}{y}$ (up to sign).
4. **Lost solutions:** $y=0$ ($dy=0$, $M=0$) is a solution.

**Answer:** $ye^{-x}-\ln|y|=C$; $y=0$.

**Check.** $U=\ln|y|-ye^{-x}$: $U'_x=ye^{-x}=\mu M$, $U'_y=\dfrac1y-e^{-x}=\dfrac{e^{-x}(e^x-y)}{y}=\mu N$. ✓

## Problem 208

**Problem.** $xy\,dx=(y^3+x^2y+x^2)\,dy$.

**Solution.**
1. **Substitution** $z=x^2$, $dz=2x\,dx$: $\dfrac{y}{2}\,dz=(y^3+zy+z)\,dy$, i.e. $z'_y-2\left(1+\dfrac1y\right)z=2y^2$ — linear in $z(y)$.
2. **Homogeneous:** $\ln|z|=2y+2\ln|y|$, $z=Cy^2e^{2y}$.
3. **Variation:** $C'y^2e^{2y}=2y^2$, $C=-e^{-2y}+C_1$; $z=Cy^2e^{2y}-y^2$.
4. **Lost solutions:** $y=0$ ($dy=0$, $M=0$) is a solution. The factor is $\mu=\dfrac{e^{-2y}}{y^3}$.

**Answer:** $x^2=y^2\left(Ce^{2y}-1\right)$; $y=0$.

**Check.** $U=\dfrac{(x^2+y^2)e^{-2y}}{2y^2}$: $U'_x=\dfrac{xe^{-2y}}{y^2}=\mu M$, $U'_y=-\dfrac{(y^3+x^2y+x^2)e^{-2y}}{y^3}=\mu N$. ✓

## Problem 209

**Problem.** $x^2y\,(y\,dx+x\,dy)=2y\,dx+x\,dy$.

**Solution.**
1. **Spot the differentials:** $y\,dx+x\,dy=d(xy)$, and $x(2y\,dx+x\,dy)=d(x^2y)$.
2. **Multiply by $x$:** $x^3y\,d(xy)=d(x^2y)$. With $u=xy$, $v=x^2y$ we have $x^3y=xv$ and $x=\dfrac vu$, so $\dfrac{v^2}{u}\,du=dv$.
3. **Separate:** $\dfrac{du}{u}=\dfrac{dv}{v^2}$, $\ln|u|=-\dfrac1v+C$, i.e. $\ln|xy|+\dfrac{1}{x^2y}=C$.
4. **Lost solutions:** $u=0$ or $v=0$: $x=0$ and $y=0$ are solutions. The factor is $\mu=\dfrac{1}{x^3y^2}$.

**Answer:** $\ln|xy|+\dfrac{1}{x^2y}=C$; $x=0$; $y=0$.

**Check.** $U=\ln|xy|+\dfrac{1}{x^2y}$: $U'_x=\dfrac1x-\dfrac{2}{x^3y}=\mu\,(x^2y^2-2y)$, $U'_y=\dfrac1y-\dfrac{1}{x^2y^2}=\mu\,(x^3y-x)$. ✓

## Problem 210

**Problem.** $(x^2-y^2+y)\,dx+x(2y-1)\,dy=0$.

**Solution.**
1. **A factor $\mu(x)$:** $M'_y=1-2y$, $N'_x=2y-1$, $\dfrac{M'_y-N'_x}{N}=\dfrac{2(1-2y)}{x(2y-1)}=-\dfrac2x$, $\mu=\dfrac1{x^2}$.
2. **Exact equation:** $\left(1-\dfrac{y^2-y}{x^2}\right)dx+\dfrac{2y-1}{x}\,dy=0$, $U=x+\dfrac{y^2-y}{x}$.
3. **Lost solutions:** the line $x=0$ is a solution ($dx=0$, $N(0,y)=0$).

**Answer:** $x^2+y^2-y=Cx$; $x=0$.

**Check.** $U'_x=1-\dfrac{y^2-y}{x^2}=\mu M$, $U'_y=\dfrac{2y-1}{x}=\mu N$. ✓

## Problem 211

**Problem.** $(2x^2y^2+y)\,dx+(x^3y-x)\,dy=0$.

**Solution.**
1. **Grouping:** $xy\,(2xy\,dx+x^2\,dy)+(y\,dx-x\,dy)=0$, i.e. $xy\,d(x^2y)-x^2\,d\!\left(\dfrac yx\right)=0$.
2. **Divide by $x^2$:** $\dfrac yx\,d(x^2y)-d\!\left(\dfrac yx\right)=0$; with $p=x^2y$, $q=\dfrac yx$: $q\,dp=dq$, $dp=\dfrac{dq}{q}$.
3. **Integrate:** $x^2y=\ln\left|\dfrac yx\right|+C$. The factor is $\mu=\dfrac{1}{xy}$.
4. **Lost solutions:** $y=0$ and $x=0$ are solutions.

**Answer:** $x^2y-\ln\left|\dfrac yx\right|=C$; $x=0$; $y=0$.

**Check.** $U=x^2y-\ln\left|\dfrac yx\right|$: $U'_x=2xy+\dfrac1x=\dfrac{2x^2y^2+y}{xy}=\mu M$, $U'_y=x^2-\dfrac1y=\dfrac{x^3y-x}{xy}=\mu N$. ✓

## Problem 212

**Problem.** $(2x^2y^3-1)\,y\,dx+(4x^2y^3-1)\,x\,dy=0$.

**Solution.**
1. **A factor of the form** $\mu=x^\alpha y^\beta$ ([[Filippov — theory#Integrating factor|integrating factor]]): $(\mu M)'_y=2(\beta+4)x^{\alpha+2}y^{\beta+3}-(\beta+1)x^\alpha y^\beta$, $(\mu N)'_x=4(\alpha+3)x^{\alpha+2}y^{\beta+3}-(\alpha+1)x^\alpha y^\beta$.
2. **Equate the coefficients:** $2(\beta+4)=4(\alpha+3)$ and $\beta+1=\alpha+1$, whence $\alpha=\beta=-2$, $\mu=\dfrac{1}{x^2y^2}$.
3. **Exact equation:** $\left(2y^2-\dfrac{1}{x^2y}\right)dx+\left(4xy-\dfrac{1}{xy^2}\right)dy=0$, $U=2xy^2+\dfrac{1}{xy}$.
4. **Lost solutions:** $x=0$ and $y=0$ are solutions.

**Answer:** $2xy^2+\dfrac{1}{xy}=C$; $x=0$; $y=0$.

**Check.** $U'_x=2y^2-\dfrac{1}{x^2y}=\mu M$, $U'_y=4xy-\dfrac{1}{xy^2}=\mu N$. ✓
