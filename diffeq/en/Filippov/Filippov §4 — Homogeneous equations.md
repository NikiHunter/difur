---
type: filippov
id: filippov-04
tags: [filippov, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Filippov §4 — Homogeneous equations

Languages: [[Филиппов §4 — Однородные уравнения|RU]] · **EN** · [[Filippov §4 — Ecuaciones homogéneas|ES]]

> [!info] Solutions by Claude — A. F. Filippov's problem book
> Problems 101–135 from § 4 of A. F. Filippov's "Problems in Differential Equations". The steps of the solutions link to the [[Filippov — theory|short theory]]; every answer is checked with sympy (`python3 scripts/check_solutions.py`).

Navigation: [[Filippov — contents|contents]] · [[Filippov — theory|theory]] · back: [[Filippov §2 — Separable equations|§2]] · next: [[Filippov §5 — First-order linear equations|§5]]

**Solve equations 101–129.** In problems 101–112 the equations are [[Filippov — theory#Homogeneous equations|homogeneous]] (substitution $y=ux$), in 113–120 they [[Filippov — theory#Equations reducible to homogeneous ones|reduce to homogeneous ones]] by a shift or a substitution, in 121–129 they are [[Filippov — theory#Generalized homogeneous equations|generalized homogeneous]] (substitution $y=z^m$).

## Problem 101

**Problem.** $(x+2y)\,dx-x\,dy=0$.

**Solution.**
1. **Type.** $M=x+2y$ and $N=-x$ are homogeneous functions of degree one: a [[Filippov — theory#Homogeneous equations|homogeneous equation]], $y'=1+\dfrac{2y}{x}$.
2. **Substitution** $y=ux$: $u+xu'=1+2u$, i.e. $xu'=1+u$.
3. **Separate:** $u=-1$ gives the solution $y=-x$; otherwise $\dfrac{du}{1+u}=\dfrac{dx}{x}$, $1+u=Cx$.
4. **Return to $y$:** $y=Cx^2-x$; the solution $y=-x$ is included for $C=0$. The line $x=0$ is an integral curve ($dx=0$ and $-x\,dy=0$).

**Answer:** $y=Cx^2-x$; $x=0$.

**Check.** $y'=2Cx-1$; $x+2y-xy'=x+2Cx^2-2x-2Cx^2+x=0$. ✓

## Problem 102

**Problem.** $(x-y)\,dx+(x+y)\,dy=0$.

**Solution.**
1. **Type:** homogeneous, $y'=\dfrac{y-x}{x+y}=\dfrac{u-1}{1+u}$.
2. **Substitution** $y=ux$: $xu'=\dfrac{u-1}{1+u}-u=-\dfrac{1+u^2}{1+u}$.
3. **Separate:** $\dfrac{(1+u)\,du}{1+u^2}=-\dfrac{dx}{x}$, $\operatorname{arctg}u+\dfrac12\ln(1+u^2)=-\ln|x|+c$.
4. **Return to $y$:** $\operatorname{arctg}\dfrac yx+\dfrac12\ln\dfrac{x^2+y^2}{x^2}+\ln|x|=c$, i.e. $\operatorname{arctg}\dfrac yx+\ln\sqrt{x^2+y^2}=C$. In polar coordinates $\varphi+\ln r=C$ — logarithmic spirals.
5. **Nothing is lost:** $1+u^2\neq0$, and the line $x=0$ is not a solution.

**Answer:** $\operatorname{arctg}\dfrac yx+\ln\sqrt{x^2+y^2}=C$.

**Check.** $d\left(\operatorname{arctg}\dfrac yx+\ln\sqrt{x^2+y^2}\right)=\dfrac{x\,dy-y\,dx+x\,dx+y\,dy}{x^2+y^2}=\dfrac{(x-y)\,dx+(x+y)\,dy}{x^2+y^2}=0$. ✓

## Problem 103

**Problem.** $(y^2-2xy)\,dx+x^2\,dy=0$.

**Solution.**
1. **Type:** homogeneous, $y'=\dfrac{2xy-y^2}{x^2}=2u-u^2$.
2. **Substitution** $y=ux$: $xu'=u-u^2$.
3. **Constant solutions:** $u=0$ and $u=1$, i.e. $y=0$ and $y=x$.
4. **Separate:** $\dfrac{du}{u(1-u)}=\dfrac{dx}{x}$, $\ln\left|\dfrac{u}{1-u}\right|=\ln|x|+c$, $\dfrac{u}{1-u}=Cx$, whence $y=\dfrac{x^2}{x+C}$.
5. **Lost solutions:** $y=x$ is included for $C=0$, $y=0$ separately; the line $x=0$ is an integral curve.

**Answer:** $y=\dfrac{x^2}{x+C}$; $y=0$; $x=0$.

**Check.** $y'=\dfrac{x^2+2Cx}{(x+C)^2}$, $y^2-2xy=-\dfrac{x^4+2Cx^3}{(x+C)^2}=-x^2y'$. ✓ The same equation — [[Test 1 — variant 3#Task 2|test 1, variant 3, task 2]].

## Problem 104

**Problem.** $2x^3y'=y(2x^2-y^2)$.

**Solution.**
1. **Type:** homogeneous, $y'=\dfrac yx-\dfrac{y^3}{2x^3}=u-\dfrac{u^3}{2}$.
2. **Substitution** $y=ux$: $xu'=-\dfrac{u^3}{2}$; $u=0$ gives the solution $y=0$.
3. **Separate:** $-\dfrac{2\,du}{u^3}=\dfrac{dx}{x}$, $\dfrac{1}{u^2}=\ln|x|+C$.
4. **Return to $y$:** $x^2=y^2(\ln|x|+C)$. The line $x=0$ is an integral curve ($dx=0$, $2x^3\,dy=0$).

**Answer:** $x^2=y^2(\ln|x|+C)$; $y=0$; $x=0$.

**Check.** Let $L=\ln|x|+C$, $y^2=\dfrac{x^2}{L}$. Then $2yy'=\dfrac{2x}{L}-\dfrac{x}{L^2}$, and with $\dfrac1L=\dfrac{y^2}{x^2}$ we get $y'=\dfrac yx-\dfrac{y^3}{2x^3}$, i.e. $2x^3y'=y(2x^2-y^2)$. ✓

## Problem 105

**Problem.** $y^2+x^2y'=xyy'$.

**Solution.**
1. **Type:** $y'(x^2-xy)=-y^2$, $y'=\dfrac{y^2}{xy-x^2}=\dfrac{u^2}{u-1}$ — homogeneous.
2. **Substitution** $y=ux$: $xu'=\dfrac{u^2}{u-1}-u=\dfrac{u}{u-1}$; $u=0$ gives the solution $y=0$.
3. **Separate:** $\dfrac{(u-1)\,du}{u}=\dfrac{dx}{x}$, $u-\ln|u|=\ln|x|+c$, i.e. $\dfrac yx=\ln|y|+c$.
4. **Explicit form:** $y=Ce^{y/x}$; $y=0$ is included for $C=0$. The line $x=0$ is an integral curve (in the form $y^2\,dx+(x^2-xy)\,dy=0$).

**Answer:** $y=Ce^{y/x}$; $x=0$.

**Check.** For $U=\ln|y|-\dfrac yx$: $U'_x=\dfrac{y}{x^2}$, $U'_y=\dfrac1y-\dfrac1x$; $y^2U'_y-(x^2-xy)U'_x=y-\dfrac{y^2}{x}-y+\dfrac{y^2}{x}=0$. ✓

## Problem 106

**Problem.** $(x^2+y^2)\,y'=2xy$.

**Solution.**
1. **Type:** homogeneous, $y'=\dfrac{2u}{1+u^2}$.
2. **Substitution** $y=ux$: $xu'=\dfrac{2u}{1+u^2}-u=\dfrac{u(1-u^2)}{1+u^2}$.
3. **Constant solutions:** $u=0$, $u=\pm1$, i.e. $y=0$, $y=\pm x$.
4. **Separate:** $\dfrac{(1+u^2)\,du}{u(1-u)(1+u)}=\dfrac{dx}{x}$; the decomposition $\dfrac1u+\dfrac{1}{1-u}-\dfrac{1}{1+u}$ gives $\ln\left|\dfrac{u}{1-u^2}\right|=\ln|x|+c$, $\dfrac{u}{1-u^2}=Cx$, i.e. $y=C(x^2-y^2)$.
5. **Rename the constant:** $x^2-y^2=Cy$; the solutions $y=\pm x$ are included for $C=0$, $y=0$ separately.

**Answer:** $x^2-y^2=Cy$; $y=0$.

**Check.** Differentiate $x^2-y^2=Cy$ and substitute $C=\dfrac{x^2-y^2}{y}$: $2x=(2y+C)\,y'=\dfrac{x^2+y^2}{y}\,y'$, i.e. $(x^2+y^2)\,y'=2xy$. ✓

## Problem 107

**Problem.** $xy'-y=x\operatorname{tg}\dfrac yx$.

**Solution.**
1. **Type:** homogeneous, $y'=u+\operatorname{tg}u$.
2. **Substitution** $y=ux$: $xu'=\operatorname{tg}u$; $\operatorname{tg}u=0$ gives the solutions $y=\pi nx$.
3. **Separate:** $\operatorname{ctg}u\,du=\dfrac{dx}{x}$, $\ln|\sin u|=\ln|x|+c$, $\sin u=Cx$; the solutions $y=\pi nx$ are included for $C=0$.

**Answer:** $\sin\dfrac yx=Cx$.

**Check.** $y=x\arcsin(Cx)$: $xy'-y=\dfrac{Cx^2}{\sqrt{1-C^2x^2}}$, and $x\operatorname{tg}\dfrac yx=x\operatorname{tg}\arcsin(Cx)=\dfrac{Cx^2}{\sqrt{1-C^2x^2}}$. ✓ The same equation — [[Test 1 — preparing for the retake#Example 2.1|test 1 retake guide, example 2.1]].

## Problem 108

**Problem.** $xy'=y-xe^{y/x}$.

**Solution.**
1. **Type:** homogeneous, $y'=u-e^{u}$.
2. **Substitution** $y=ux$: $xu'=-e^{u}$; there are no constant solutions ($e^u\neq0$).
3. **Separate:** $e^{-u}\,du=-\dfrac{dx}{x}$, $-e^{-u}=-\ln|x|+c$, $e^{-u}=\ln|x|+C$.
4. **Explicit form:** $u=-\ln(\ln|x|+C)$, $y=-x\ln(\ln|x|+C)$.

**Answer:** $y=-x\ln\left(\ln|x|+C\right)$.

**Check.** $y'=-\ln(\ln|x|+C)-\dfrac{1}{\ln|x|+C}$, $xy'-y=-\dfrac{x}{\ln|x|+C}$, and $-xe^{y/x}=-\dfrac{x}{\ln|x|+C}$. ✓ The same equation — [[Test 1 — demo version#Task 2|test 1 demo, task 2]].

## Problem 109

**Problem.** $xy'-y=(x+y)\ln\dfrac{x+y}{x}$.

**Solution.**
1. **Type:** homogeneous, $y'=u+(1+u)\ln(1+u)$, domain $1+u>0$.
2. **Substitution** $y=ux$: $xu'=(1+u)\ln(1+u)$; $\ln(1+u)=0$ gives the solution $u=0$, i.e. $y=0$.
3. **Separate:** $\dfrac{du}{(1+u)\ln(1+u)}=\dfrac{dx}{x}$, $\ln\left|\ln(1+u)\right|=\ln|x|+c$, $\ln(1+u)=Cx$.
4. **Explicit form:** $1+u=e^{Cx}$, $y=x\left(e^{Cx}-1\right)$; $y=0$ is included for $C=0$.

**Answer:** $y=x\left(e^{Cx}-1\right)$.

**Check.** $y'=e^{Cx}-1+Cxe^{Cx}$, $xy'-y=Cx^2e^{Cx}$, and $(x+y)\ln\dfrac{x+y}{x}=xe^{Cx}\cdot Cx$. ✓

## Problem 110

**Problem.** $xy'=y\cos\ln\dfrac yx$.

**Solution.**
1. **Type:** homogeneous, $y'=u\cos\ln u$, domain $u>0$.
2. **Substitution** $y=ux$: $xu'=u(\cos\ln u-1)$; $\cos\ln u=1$ gives $\ln u=2\pi n$, i.e. the solutions $y=e^{2\pi n}x$.
3. **Separate:** $\dfrac{du}{u(\cos\ln u-1)}=\dfrac{dx}{x}$. With $v=\ln u$: $\dfrac{dv}{\cos v-1}=\dfrac{dx}{x}$; since $\cos v-1=-2\sin^2\dfrac v2$, $\displaystyle\int\frac{dv}{\cos v-1}=\operatorname{ctg}\frac v2$.
4. **General integral:** $\operatorname{ctg}\left(\dfrac12\ln\dfrac yx\right)=\ln|x|+C$.

**Answer:** $\operatorname{ctg}\left(\dfrac12\ln\dfrac yx\right)=\ln|x|+C$; $y=e^{2\pi n}x$, $n\in\mathbb Z$.

**Check.** For $x>0$ the answer gives $v=\ln\dfrac yx=2\operatorname{arcctg}(\ln x+C)$, $xv'=-\dfrac{2}{1+(\ln x+C)^2}$, and $\cos v-1=\dfrac{\operatorname{ctg}^2(v/2)-1}{\operatorname{ctg}^2(v/2)+1}-1=-\dfrac{2}{1+(\ln x+C)^2}$; hence $xu'=u\,xv'=u(\cos\ln u-1)$. ✓

## Problem 111

**Problem.** $(y+\sqrt{xy})\,dx=x\,dy$.

**Solution.**
1. **Type:** homogeneous; domain $xy\ge0$.
2. **For $x>0$, $y\ge0$:** $\sqrt{xy}=x\sqrt u$, $y'=u+\sqrt u$, $xu'=\sqrt u$; $u=0$ gives the solution $y=0$. Separate: $\dfrac{du}{\sqrt u}=\dfrac{dx}{x}$, $2\sqrt u=\ln x+C$, $y=\dfrac x4(\ln x+C)^2$ for $\ln x+C\ge0$.
3. **For $x<0$, $y\le0$:** $\sqrt{xy}=|x|\sqrt u=-x\sqrt u$, $y'=u-\sqrt u$, $xu'=-\sqrt u$, $2\sqrt u=C-\ln|x|$, $y=\dfrac x4\left(C-\ln|x|\right)^2$ for $C-\ln|x|\ge0$.
4. **The line $x=0$** is an integral curve ($dx=0$, $x\,dy=0$).

**Answer:** $y=\dfrac x4(\ln x+C)^2$ for $x>0$, $\ln x+C\ge0$; $y=\dfrac x4\left(C-\ln|x|\right)^2$ for $x<0$, $C-\ln|x|\ge0$; $y=0$; $x=0$.

**Check.** For $x>0$, $w=\ln x+C\ge0$: $y'=\dfrac{w^2}{4}+\dfrac w2$, $xy'-y=\dfrac{xw}{2}=\sqrt{x\cdot\dfrac{xw^2}{4}}=\sqrt{xy}$. ✓ The case $x<0$ is checked with sympy. ✓

## Problem 112

**Problem.** $xy'=\sqrt{x^2-y^2}+y$.

**Solution.**
1. **Type:** homogeneous; domain $|y|\le|x|$.
2. **For $x>0$:** $\sqrt{x^2-y^2}=x\sqrt{1-u^2}$, $xu'=\sqrt{1-u^2}$; $u=\pm1$ gives the solutions $y=\pm x$. Separate: $\dfrac{du}{\sqrt{1-u^2}}=\dfrac{dx}{x}$, $\arcsin u=\ln x+C$.
3. **For $x<0$:** $\sqrt{x^2-y^2}=-x\sqrt{1-u^2}$, $xu'=-\sqrt{1-u^2}$, $\arcsin u=C-\ln|x|$.

**Answer:** $\arcsin\dfrac yx=\ln x+C$ for $x>0$; $\arcsin\dfrac yx=C-\ln|x|$ for $x<0$; $y=\pm x$.

**Check.** $x>0$, $y=x\sin\theta$, $\theta=\ln x+C\in\left[-\dfrac\pi2,\dfrac\pi2\right]$: $y'=\sin\theta+\cos\theta$, $xy'-y=x\cos\theta=\sqrt{x^2-y^2}$. ✓ $y=\pm x$: $\pm x-0=\pm x$. ✓

## Problem 113

**Problem.** $(2x-4y+6)\,dx+(x+y-3)\,dy=0$.

**Solution.**
1. **Type:** [[Filippov — theory#Equations reducible to homogeneous ones|reducible to a homogeneous equation]]: the lines $2x-4y+6=0$ and $x+y-3=0$ meet at the point $(1,2)$.
2. **Shift** $x=X+1$, $y=Y+2$: $(2X-4Y)\,dX+(X+Y)\,dY=0$, $Y'=\dfrac{4Y-2X}{X+Y}=\dfrac{4u-2}{1+u}$.
3. **Substitution** $Y=uX$: $Xu'=\dfrac{4u-2-u-u^2}{1+u}=-\dfrac{(u-1)(u-2)}{1+u}$; $u=1$ and $u=2$ are solutions.
4. **Separate:** $\dfrac{(1+u)\,du}{(u-1)(u-2)}=-\dfrac{dX}{X}$; $\dfrac{1+u}{(u-1)(u-2)}=-\dfrac{2}{u-1}+\dfrac{3}{u-2}$, so $-2\ln|u-1|+3\ln|u-2|=-\ln|X|+c$, $\dfrac{(u-2)^3}{(u-1)^2}=\dfrac CX$, i.e. $(Y-2X)^3=C(Y-X)^2$.
5. **Shift back:** $Y-2X=y-2x$, $Y-X=y-x-1$. The solution $u=2$ ($y=2x$) is included for $C=0$, $u=1$ ($y=x+1$) separately.

**Answer:** $(y-2x)^3=C(y-x-1)^2$; $y=x+1$.

**Check.** $y=x+1$: $(2x-4x-4+6)+(x+x+1-3)\cdot1=0$. ✓ The general integral is checked with sympy: $M\,U'_y-N\,U'_x\equiv0$ for $U=\dfrac{(y-2x)^3}{(y-x-1)^2}$. ✓

## Problem 114

**Problem.** $(2x+y+1)\,dx-(4x+2y-3)\,dy=0$.

**Solution.**
1. **Type:** the lines $2x+y+1=0$ and $4x+2y-3=0$ are parallel, so we [[Filippov — theory#Equations reducible to homogeneous ones|substitute]] $z=2x+y$, $dy=dz-2\,dx$.
2. **Substitute:** $(z+1)\,dx-(2z-3)(dz-2\,dx)=0$, i.e. $5(z-1)\,dx=(2z-3)\,dz$; $z=1$ gives the solution $2x+y=1$.
3. **Separate:** $5\,dx=\left(2-\dfrac{1}{z-1}\right)dz$, $5x=2z-\ln|z-1|+c$.
4. **Return:** $5x=4x+2y-\ln|2x+y-1|+c$, i.e. $2x+y-1=Ce^{2y-x}$; $z=1$ is included for $C=0$.

**Answer:** $2x+y-1=Ce^{2y-x}$.

**Check.** For $U=(2x+y-1)e^{x-2y}$: $U'_x=(2x+y+1)e^{x-2y}$, $U'_y=-(4x+2y-3)e^{x-2y}$ — exactly $M$ and $N$ multiplied by $e^{x-2y}$. ✓

## Problem 115

**Problem.** $x-y-1+(y-x+2)\,y'=0$.

**Solution.**
1. **Type:** only $x-y$ occurs, so we [[Filippov — theory#Reduction to a separable equation by substitution|substitute]] $z=x-y$, $y'=1-z'$.
2. **Substitute:** $(z-1)+(2-z)(1-z')=0$, i.e. $(2-z)\,z'=1$.
3. **Separate:** $(2-z)\,dz=dx$, $-\dfrac{(2-z)^2}{2}=x+c$, $(z-2)^2=C-2x$.
4. **Return:** $(x-y-2)^2=C-2x$; nothing is lost.

**Answer:** $(x-y-2)^2=C-2x$, i.e. $y=x-2\pm\sqrt{C-2x}$.

**Check.** $y=x-2+\sqrt{C-2x}$: $y'=1-\dfrac{1}{\sqrt{C-2x}}$, $x-y-1=1-\sqrt{C-2x}$, $y-x+2=\sqrt{C-2x}$, and the sum is $1-\sqrt{C-2x}+\sqrt{C-2x}-1=0$. ✓

## Problem 116

**Problem.** $(x+4y)\,y'=2x+3y-5$.

**Solution.**
1. **Type:** the lines $x+4y=0$ and $2x+3y-5=0$ meet at the point $(4,-1)$.
2. **Shift** $x=X+4$, $y=Y-1$: $Y'=\dfrac{2X+3Y}{X+4Y}=\dfrac{2+3u}{1+4u}$.
3. **Substitution** $Y=uX$: $Xu'=\dfrac{2+2u-4u^2}{1+4u}=-\dfrac{2(2u+1)(u-1)}{1+4u}$; $u=1$, $u=-\dfrac12$ are solutions.
4. **Separate:** $\dfrac{(1+4u)\,du}{(2u+1)(u-1)}=-\dfrac{2\,dX}{X}$; $\dfrac{1+4u}{(2u+1)(u-1)}=\dfrac{2/3}{2u+1}+\dfrac{5/3}{u-1}$, so $\dfrac13\ln|2u+1|+\dfrac53\ln|u-1|=-2\ln|X|+c$, i.e. $(2u+1)(u-1)^5X^6=C$, $(X+2Y)(Y-X)^5=C$.
5. **Shift back:** $X+2Y=x+2y-2$, $Y-X=y-x+5$; the solutions $u=1$, $u=-\dfrac12$ are included for $C=0$.

**Answer:** $(x+2y-2)(y-x+5)^5=C$.

**Check.** For $U=(x+2y-2)(y-x+5)^5$: $U'_x=-3(y-x+5)^4(2x+3y-5)$, $U'_y=3(y-x+5)^4(x+4y)$, hence $dU=3(y-x+5)^4\bigl[(x+4y)\,dy-(2x+3y-5)\,dx\bigr]=0$ by the equation. ✓

## Problem 117

**Problem.** $(y+2)\,dx=(2x+y-4)\,dy$.

**Solution.**
1. **Type:** the lines $y+2=0$ and $2x+y-4=0$ meet at the point $(3,-2)$.
2. **Shift** $x=X+3$, $y=Y-2$: $Y\,dX=(2X+Y)\,dY$.
3. **$X(Y)$ is more convenient:** $\dfrac{dX}{dY}=\dfrac{2X}{Y}+1$. Substitution $X=vY$: $Yv'=v+1$; $v=-1$ gives the solution $X=-Y$.
4. **Separate:** $\dfrac{dv}{v+1}=\dfrac{dY}{Y}$, $v+1=CY$, $X=CY^2-Y$.
5. **Shift back:** $x-3=C(y+2)^2-y-2$, i.e. $x+y-1=C(y+2)^2$. We divided by $Y$: $y=-2$ is a solution ($dy=0$, $(y+2)\,dx=0$).

**Answer:** $x+y-1=C(y+2)^2$; $y=-2$.

**Check.** $x=C(y+2)^2-y+1$: $x'_y=2C(y+2)-1$, $(y+2)\,x'_y=2C(y+2)^2-(y+2)=2x+y-4$. ✓

## Problem 118

**Problem.** $y'=2\left(\dfrac{y+2}{x+y-1}\right)^2$.

**Solution.**
1. **Type:** the lines $y+2=0$ and $x+y-1=0$ meet at the point $(3,-2)$.
2. **Shift** $X=x-3$, $Y=y+2$: $Y'=2\left(\dfrac{Y}{X+Y}\right)^2=\dfrac{2u^2}{(1+u)^2}$.
3. **Substitution** $Y=uX$: $Xu'=\dfrac{2u^2-u(1+u)^2}{(1+u)^2}=-\dfrac{u(1+u^2)}{(1+u)^2}$; $u=0$ gives the solution $y=-2$.
4. **Separate:** $\dfrac{(1+u)^2\,du}{u(1+u^2)}=-\dfrac{dX}{X}$; $\dfrac{(1+u)^2}{u(1+u^2)}=\dfrac1u+\dfrac{2}{1+u^2}$, so $\ln|u|+2\operatorname{arctg}u=-\ln|X|+c$, i.e. $\ln|Y|+2\operatorname{arctg}\dfrac YX=c$.
5. **Shift back:** $y+2=C\exp\left(-2\operatorname{arctg}\dfrac{y+2}{x-3}\right)$; $y=-2$ is included for $C=0$.

**Answer:** $y+2=C\exp\left(-2\operatorname{arctg}\dfrac{y+2}{x-3}\right)$.

**Check.** For $U=\ln|y+2|+2\operatorname{arctg}\dfrac{y+2}{x-3}$ with $X=x-3$, $Y=y+2$: $U'_x=-\dfrac{2Y}{X^2+Y^2}$, $U'_y=\dfrac1Y+\dfrac{2X}{X^2+Y^2}=\dfrac{(X+Y)^2}{Y(X^2+Y^2)}$, and $-\dfrac{U'_x}{U'_y}=\dfrac{2Y^2}{(X+Y)^2}=y'$. ✓

## Problem 119

**Problem.** $(y'+1)\ln\dfrac{y+x}{x+3}=\dfrac{y+x}{x+3}$.

**Solution.**
1. **Substitution:** $z=x+y$, $t=x+3$; then $z'=y'+1$, and the equation $z'\ln\dfrac zt=\dfrac zt$ is [[Filippov — theory#Homogeneous equations|homogeneous]] in $z(t)$.
2. **Substitution** $z=ut$: $u+tu'=\dfrac{u}{\ln u}$, i.e. $tu'=\dfrac{u(1-\ln u)}{\ln u}$.
3. **Constant solution** $\ln u=1$: $z=et$, i.e. $y=(e-1)x+3e$. (For $u=1$ the equation gives $0=1$ — no solution passes through such points.)
4. **Separate:** $\dfrac{\ln u\,du}{u(1-\ln u)}=\dfrac{dt}{t}$; with $w=\ln u$: $\dfrac{w\,dw}{1-w}=\dfrac{dt}{t}$, $-w-\ln|1-w|=\ln|t|+c$, i.e. $ut\,(1-\ln u)=C$.
5. **Return:** $ut=z=x+y$, so $(x+y)\left(1-\ln\dfrac{x+y}{x+3}\right)=C$; the solution from step 3 is included for $C=0$.

**Answer:** $(x+y)\left(1-\ln\dfrac{x+y}{x+3}\right)=C$.

**Check.** Let $L=\ln\dfrac{x+y}{x+3}$. Differentiate the answer: $(1+y')(1-L)-(x+y)\left(\dfrac{1+y'}{x+y}-\dfrac{1}{x+3}\right)=0$, i.e. $-(1+y')L+\dfrac{x+y}{x+3}=0$ — which is the equation. ✓

## Problem 120

**Problem.** $y'=\dfrac{y+2}{x+1}+\operatorname{tg}\dfrac{y-2x}{x+1}$.

**Solution.**
1. **Shift** $x=X-1$, $y=Y-2$: $\dfrac{y+2}{x+1}=\dfrac YX$, $y-2x=Y-2X$, so $Y'=\dfrac YX+\operatorname{tg}\left(\dfrac YX-2\right)$ — homogeneous.
2. **Substitution** $Y=uX$: $Xu'=\operatorname{tg}(u-2)$; $\operatorname{tg}(u-2)=0$ gives the solutions $u=2+\pi n$.
3. **Separate:** $\operatorname{ctg}(u-2)\,du=\dfrac{dX}{X}$, $\ln|\sin(u-2)|=\ln|X|+c$, $\sin(u-2)=CX$.
4. **Return:** $u-2=\dfrac{y-2x}{x+1}$, so $\sin\dfrac{y-2x}{x+1}=C(x+1)$; the solutions from step 2 are included for $C=0$.

**Answer:** $\sin\dfrac{y-2x}{x+1}=C(x+1)$.

**Check.** $y=2x+(x+1)\arcsin(C(x+1))$: $y'=2+\arcsin(C(x+1))+\operatorname{tg}\arcsin(C(x+1))$, and $\dfrac{y+2}{x+1}=2+\arcsin(C(x+1))$. ✓

## Problem 121

**Problem.** $x^3(y'-x)=y^2$.

**Solution.**
1. **Dimensions** ([[Filippov — theory#Generalized homogeneous equations|generalized homogeneous]]): $x^3y'$ has dimension $3+m-1$, $x^4$ has $4$, $y^2$ has $2m$. They are all equal for $m=2$.
2. **Substitution** $y=ux^2$, $y'=u'x^2+2ux$: $x^3(u'x^2+2ux-x)=u^2x^4$, i.e. $xu'=u^2-2u+1=(u-1)^2$.
3. **Constant solution** $u=1$: $y=x^2$.
4. **Separate:** $\dfrac{du}{(u-1)^2}=\dfrac{dx}{x}$, $-\dfrac{1}{u-1}=\ln|x|+C$, $u=1-\dfrac{1}{\ln|x|+C}$.

**Answer:** $y=x^2-\dfrac{x^2}{\ln|x|+C}$; $y=x^2$.

**Check.** $y=x^2$: $x^3(2x-x)=x^4=y^2$. ✓ General: with $L=\ln|x|+C$, $y'=2x-\dfrac{2x}{L}+\dfrac{x}{L^2}$, $x^3(y'-x)=x^4\left(1-\dfrac2L+\dfrac1{L^2}\right)=x^4\left(1-\dfrac1L\right)^2=y^2$. ✓

## Problem 122

**Problem.** $2x^2y'=y^3+xy$.

**Solution.**
1. **Dimensions:** $x^2y'$ has $m+1$, $y^3$ has $3m$, $xy$ has $m+1$; the equality $m+1=3m$ gives $m=\dfrac12$.
2. **Substitution** for $x>0$: $y=u\sqrt x$, $y'=u'\sqrt x+\dfrac{u}{2\sqrt x}$: $2x^{5/2}u'+x^{3/2}u=x^{3/2}(u^3+u)$, i.e. $2xu'=u^3$; $u=0$ gives the solution $y=0$.
3. **Separate:** $\dfrac{2\,du}{u^3}=\dfrac{dx}{x}$, $-\dfrac1{u^2}=\ln|x|-C$, i.e. $u^2=\dfrac1{C-\ln|x|}$, $y^2=\dfrac{x}{C-\ln|x|}$.
4. **For $x<0$** the substitution $y=u\sqrt{-x}$ gives the same answer. The line $x=0$ is an integral curve.

**Answer:** $y^2=\dfrac{x}{C-\ln|x|}$; $y=0$; $x=0$.

**Check.** Let $L=C-\ln|x|$, $y^2=\dfrac xL$: $2yy'=\dfrac{L+1}{L^2}$, $2x^2y'=\dfrac{x^2(L+1)}{yL^2}$, while $y^3+xy=y\left(\dfrac xL+x\right)=\dfrac{xy(L+1)}{L}$; they are equal because $\dfrac{x}{L}=y^2$. ✓

## Problem 123

**Problem.** $2x\,dy+(x^2y^4+1)\,y\,dx=0$.

**Solution.**
1. **Dimensions:** $x\,dy$ has $1+m$, $x^2y^5\,dx$ has $3+5m$, $y\,dx$ has $m+1$; the equality $1+m=3+5m$ gives $m=-\dfrac12$.
2. **Substitution** for $x>0$: $y=\dfrac{u}{\sqrt x}$, $y'=\dfrac{u'}{\sqrt x}-\dfrac{u}{2x^{3/2}}$; substituting into $2xy'+x^2y^5+y=0$ we get $2xu'=-u^5$; $u=0$ gives the solution $y=0$.
3. **Separate:** $\dfrac{2\,du}{u^5}=-\dfrac{dx}{x}$, $\dfrac{1}{2u^4}=\ln|x|+c$, i.e. $\dfrac{1}{u^4}=2\ln|x|+C$.
4. **Return:** $u^4=x^2y^4$, so $x^2y^4(2\ln|x|+C)=1$. The line $x=0$ is an integral curve.

This equation is also a [[Filippov — theory#Bernoulli equation|Bernoulli equation]] $2xy'+y=-x^2y^5$.

**Answer:** $x^2y^4\left(2\ln|x|+C\right)=1$; $y=0$; $x=0$.

**Check.** Let $L=2\ln|x|+C$, $y^4=\dfrac{1}{x^2L}$: $4y^3y'=-\dfrac{2}{x^3L}\left(1+\dfrac1L\right)$, whence $2xy'=-\dfrac{y^4}{y^3}\left(1+\dfrac1L\right)=-y-\dfrac yL=-y-x^2y^5$ (because $\dfrac1L=x^2y^4$), i.e. $2xy'+(x^2y^4+1)y=0$. ✓

## Problem 124

**Problem.** $y\,dx+x(2xy+1)\,dy=0$.

**Solution.**
1. **Dimensions:** $y\,dx$ has $m+1$, $x^2y\,dy$ has $2m+2$, $x\,dy$ has $m+1$; the equality $m+1=2m+2$ gives $m=-1$.
2. **Substitution** $y=\dfrac ux$ (i.e. $u=xy$), $y'=\dfrac{u'}{x}-\dfrac{u}{x^2}$: $\dfrac ux+(2u+1)\left(u'-\dfrac ux\right)=0$, i.e. $(2u+1)\,xu'=2u^2$.
3. **Constant solution** $u=0$: $xy=0$, i.e. $y=0$ and $x=0$.
4. **Separate:** $\dfrac{(2u+1)\,du}{2u^2}=\dfrac{dx}{x}$, $\ln|u|-\dfrac{1}{2u}=\ln|x|+c$, i.e. $\ln|y|-\dfrac{1}{2xy}=C$.

**Answer:** $\ln|y|-\dfrac{1}{2xy}=C$; $y=0$; $x=0$.

**Check.** For $U=\ln|y|-\dfrac{1}{2xy}$: $U'_x=\dfrac{1}{2x^2y}$, $U'_y=\dfrac1y+\dfrac{1}{2xy^2}$; $y\,U'_y-x(2xy+1)\,U'_x=1+\dfrac{1}{2xy}-\dfrac{2xy+1}{2xy}=0$. ✓

## Problem 125

**Problem.** $2y'+x=4\sqrt y$.

**Solution.**
1. **Dimensions:** $y'$ has $m-1$, $x$ has $1$, $\sqrt y$ has $\dfrac m2$; they are all equal for $m=2$.
2. **Substitution** $y=z^2$ ($z=\sqrt y\ge0$): $4zz'+x=4z$, i.e. $z'=1-\dfrac{x}{4z}$ — homogeneous.
3. **Substitution** $z=vx$: $xv'=1-v-\dfrac{1}{4v}=-\dfrac{(2v-1)^2}{4v}$; $v=\dfrac12$ gives the solution $z=\dfrac x2$, i.e. $y=\dfrac{x^2}{4}$ for $x\ge0$.
4. **Separate:** $\dfrac{4v\,dv}{(2v-1)^2}=-\dfrac{dx}{x}$; $\dfrac{4v}{(2v-1)^2}=\dfrac{2}{2v-1}+\dfrac{2}{(2v-1)^2}$, so $\ln|2v-1|-\dfrac{1}{2v-1}=-\ln|x|+c$, i.e. $\ln|2z-x|-\dfrac{x}{2z-x}=c$.

Here $\alpha=1$, $\beta=\dfrac12$ in the notation of problem 133, and $m=\alpha+1=2$.

**Answer:** $\ln\left|2\sqrt y-x\right|-\dfrac{x}{2\sqrt y-x}=C$; $y=\dfrac{x^2}{4}$, $x\ge0$.

**Check.** $y=\dfrac{x^2}{4}$, $x\ge0$: $2\cdot\dfrac x2+x=2x=4\cdot\dfrac x2$. ✓ For $U=\ln|w|-\dfrac xw$, $w=2\sqrt y-x$: $U'_x=-\dfrac{2w+x}{w^2}$, $U'_y=\dfrac{2}{w^2}$, and $(x-4\sqrt y)\,U'_y-2\,U'_x=\dfrac{2x-8\sqrt y+4w+2x}{w^2}=0$. ✓

## Problem 126

**Problem.** $y'=y^2-\dfrac{2}{x^2}$.

**Solution.**
1. **Dimensions:** $y'$ has $m-1$, $y^2$ has $2m$, $\dfrac{1}{x^2}$ has $-2$; they are all equal for $m=-1$.
2. **Substitution** $y=\dfrac ux$: $\dfrac{u'}{x}-\dfrac{u}{x^2}=\dfrac{u^2-2}{x^2}$, i.e. $xu'=u^2+u-2=(u+2)(u-1)$.
3. **Constant solutions:** $u=1$, $u=-2$, i.e. $y=\dfrac1x$, $y=-\dfrac2x$.
4. **Separate:** $\dfrac{du}{(u+2)(u-1)}=\dfrac{dx}{x}$, $\dfrac13\ln\left|\dfrac{u-1}{u+2}\right|=\ln|x|+c$, $\dfrac{u-1}{u+2}=Cx^3$, $u=\dfrac{1+2Cx^3}{1-Cx^3}$.
5. **Lost solutions:** $y=\dfrac1x$ is included for $C=0$, $y=-\dfrac2x$ separately.

This is also a [[Filippov — theory#Riccati equation|Riccati equation]] with the particular solution $y=\dfrac1x$; here $\alpha=-2$, $\beta=2$ (problem 133), $m=\alpha+1=-1$.

**Answer:** $y=\dfrac{1+2Cx^3}{x(1-Cx^3)}$; $y=-\dfrac2x$.

**Check.** $y=-\dfrac2x$: $\dfrac{2}{x^2}=\dfrac{4}{x^2}-\dfrac{2}{x^2}$. ✓ The general solution is checked with sympy by substitution. ✓

## Problem 127

**Problem.** $2xy'+y=y^2\sqrt{x-x^2y^2}$.

**Solution.**
1. **Dimensions:** under the root $x$ and $x^2y^2$ must have the same dimension: $1=2+2m$, $m=-\dfrac12$ (then the other terms agree as well).
2. **Substitution** for $x>0$: $y=\dfrac{u}{\sqrt x}$; then $x-x^2y^2=x(1-u^2)$ and the equation becomes $2xu'=u^2\sqrt{1-u^2}$.
3. **Constant solutions:** $u=0$ and $u=\pm1$, i.e. $y=0$ and $y=\pm\dfrac{1}{\sqrt x}$.
4. **Separate:** $\dfrac{2\,du}{u^2\sqrt{1-u^2}}=\dfrac{dx}{x}$; since $\displaystyle\int\frac{du}{u^2\sqrt{1-u^2}}=-\frac{\sqrt{1-u^2}}{u}$, we get $\dfrac{2\sqrt{1-u^2}}{u}=C-\ln x$.
5. **Return** ($u=y\sqrt x$): $2\sqrt{1-xy^2}=y\sqrt x\,(C-\ln x)$.

**Answer:** $2\sqrt{1-xy^2}=y\sqrt x\,(C-\ln x)$; $y=0$; $y=\pm\dfrac1{\sqrt x}$.

**Check.** $y=\dfrac1{\sqrt x}$: $2x\cdot\left(-\dfrac{1}{2x^{3/2}}\right)+\dfrac1{\sqrt x}=0$ and $\sqrt{x-x}=0$. ✓ The general integral gives $y=\dfrac{2}{\sqrt{x\left(4+(C-\ln x)^2\right)}}$ — checked with sympy by substitution. ✓

## Problem 128

**Problem.** $\dfrac23xyy'=\sqrt{x^6-y^4}+y^2$.

**Solution.**
1. **Dimensions:** under the root $6=4m$, $m=\dfrac32$; it is convenient to take $w=y^2$ (dimension $3$): $\dfrac{2}{3}xyy'=\dfrac13xw'$, and the equation $\dfrac13xw'=\sqrt{x^6-w^2}+w$ is homogeneous of degree $3$.
2. **Substitution** $w=vx^3$ for $x>0$: $\dfrac13x(v'x^3+3vx^2)=x^3\sqrt{1-v^2}+vx^3$, i.e. $xv'=3\sqrt{1-v^2}$.
3. **Constant solutions:** $v=\pm1$; for $x>0$ it is $v=1$, i.e. $y^2=x^3$.
4. **Separate:** $\dfrac{dv}{\sqrt{1-v^2}}=\dfrac{3\,dx}{x}$, $\arcsin v=3\ln x+C$, $y^2=x^3\sin(3\ln x+C)$.
5. **For $x<0$:** $\sqrt{x^6}=-x^3$, $xv'=-3\sqrt{1-v^2}$, $\arcsin v=C-3\ln|x|$, and the constant solution is $v=-1$, i.e. $y^2=-x^3$.

**Answer:** for $x>0$: $y^2=x^3\sin(3\ln x+C)$ and $y^2=x^3$; for $x<0$: $y^2=x^3\sin\left(C-3\ln|x|\right)$ and $y^2=-x^3$.

**Check.** $y^2=x^3$ ($x>0$): $2yy'=3x^2$, $\dfrac23xyy'=x^3$, and $\sqrt{x^6-x^6}+x^3=x^3$. ✓ The general solution for $x>0$ is checked with sympy. ✓

## Problem 129

**Problem.** $2y+(x^2y+1)\,xy'=0$.

**Solution.**
1. **Dimensions:** $y$ has $m$, $x^3yy'$ has $2m+2$, $xy'$ has $m$; the equality $m=2m+2$ gives $m=-2$.
2. **Substitution** $y=\dfrac{u}{x^2}$, $y'=\dfrac{u'}{x^2}-\dfrac{2u}{x^3}$: $2u+(u+1)(xu'-2u)=0$, i.e. $(u+1)\,xu'=2u^2$.
3. **Constant solution** $u=0$: $y=0$; the line $x=0$ is an integral curve as well.
4. **Separate:** $\dfrac{(u+1)\,du}{u^2}=\dfrac{2\,dx}{x}$, $\ln|u|-\dfrac1u=2\ln|x|+c$, i.e. $\ln|y|-\dfrac{1}{x^2y}=C$.

**Answer:** $\ln|y|-\dfrac{1}{x^2y}=C$; $y=0$; $x=0$.

**Check.** For $U=\ln|y|-\dfrac{1}{x^2y}$: $U'_x=\dfrac{2}{x^3y}$, $U'_y=\dfrac1y+\dfrac{1}{x^2y^2}$; $2y\,U'_y-(x^2y+1)\,x\,U'_x=2+\dfrac{2}{x^2y}-\dfrac{2(x^2y+1)}{x^2y}=0$. ✓

## Problem 130

**Problem.** Find the trajectories that cross the curves of the given family at an angle of $45°$, the angle from the tangent of the curve to the tangent of the trajectory being measured in the negative direction: a) $y=x\ln Cx$; b) $(x-3y)^4=Cxy^6$.

**Solution** ([[Filippov — theory#Orthogonal and isogonal trajectories|isogonal trajectories]]). If a curve of the family has slope $f$ and the angle $45°$ is measured clockwise, the slope of the trajectory is $\dfrac{f-1}{1+f}$.

**a)**
1. **Equation of the family:** $y'=\ln Cx+1=\dfrac yx+1$, i.e. $f=\dfrac yx+1$.
2. **Trajectories:** $y'=\dfrac{f-1}{1+f}=\dfrac{y}{2x+y}$ — homogeneous.
3. **Substitution** $y=ux$: $xu'=\dfrac{u}{2+u}-u=-\dfrac{u(1+u)}{2+u}$; $u=0$ and $u=-1$ give the solutions $y=0$, $y=-x$.
4. **Separate:** $\dfrac{(2+u)\,du}{u(1+u)}=-\dfrac{dx}{x}$; $\dfrac{2+u}{u(1+u)}=\dfrac2u-\dfrac{1}{1+u}$, so $\dfrac{u^2}{1+u}=\dfrac Cx$, i.e. $y^2=C(x+y)$; $y=0$ is included for $C=0$.

**b)**
1. **Equation of the family.** Take logarithms: $4\ln|x-3y|=\ln|C|+\ln|x|+6\ln|y|$; differentiate: $\dfrac{4(1-3y')}{x-3y}=\dfrac1x+\dfrac{6y'}{y}$, whence $f=y'=\dfrac{y(x+y)}{2x(x-y)}$.
2. **Trajectories:** $y'=\dfrac{f-1}{1+f}=\dfrac{y^2+3xy-2x^2}{2x^2-xy+y^2}=\dfrac{u^2+3u-2}{u^2-u+2}$.
3. **Substitution** $y=ux$: $xu'=-\dfrac{u^3-2u^2-u+2}{u^2-u+2}=-\dfrac{(u-2)(u-1)(u+1)}{u^2-u+2}$; $u=2$, $u=1$, $u=-1$ are solutions.
4. **Separate:** $\dfrac{u^2-u+2}{(u-2)(u-1)(u+1)}=\dfrac{4/3}{u-2}-\dfrac{1}{u-1}+\dfrac{2/3}{u+1}$, so $\dfrac43\ln|u-2|-\ln|u-1|+\dfrac23\ln|u+1|=-\ln|x|+c$, i.e. $\dfrac{(u-2)^4(u+1)^2}{(u-1)^3}=\dfrac{C}{x^3}$.
5. **Return:** $(y-2x)^4(x+y)^2=C(y-x)^3$; $u=2$ and $u=-1$ are included for $C=0$, $u=1$ ($y=x$) separately.

**Answer:** a) $y^2=C(x+y)$ and $y=-x$; b) $(y-2x)^4(x+y)^2=C(y-x)^3$ and $y=x$.

**Check.** For both parts sympy checks the equation of the family, the formula $\dfrac{f-1}{1+f}$ and the general integral of the trajectories. For example, a) $y=-x$: $y'=-1=\dfrac{-x}{2x-x}$. ✓

## Problem 131

**Problem.** Find a curve such that the point where any tangent meets the axis of abscissas is equidistant from the point of tangency and from the origin.

**Solution.**
1. **The tangent** ([[Filippov — theory#The tangent line in geometric problems|formulas]]) at $(x,y)$ meets the axis $Ox$ at $T=\left(x-\dfrac{y}{y'},0\right)$.
2. **Condition:** $|OT|^2=|TP|^2$ with $P=(x,y)$: $\left(x-\dfrac{y}{y'}\right)^2=\dfrac{y^2}{y'^2}+y^2$, i.e. $x^2-\dfrac{2xy}{y'}=y^2$, $y'=\dfrac{2xy}{x^2-y^2}$.
3. **Homogeneous:** $y=ux$, $xu'=\dfrac{2u}{1-u^2}-u=\dfrac{u(1+u^2)}{1-u^2}$.
4. **Separate:** $\dfrac{(1-u^2)\,du}{u(1+u^2)}=\dfrac{dx}{x}$; $\dfrac{1-u^2}{u(1+u^2)}=\dfrac1u-\dfrac{2u}{1+u^2}$, so $\dfrac{u}{1+u^2}=Cx$, i.e. $y=C(x^2+y^2)$.

**Answer:** the circles $x^2+y^2=Cy$ — centred on the axis $Oy$ and tangent to the axis $Ox$ at the origin.

**Check.** With $y'=\dfrac{2xy}{x^2-y^2}$ the equality of step 2 holds identically; the general integral $\dfrac{x^2+y^2}{y}=C$ is checked with sympy. ✓

## Problem 132

**Problem.** Find a curve such that the distance from the origin to any tangent equals the abscissa of the point of tangency.

**Solution.**
1. **The distance** from $O$ to the tangent ([[Filippov — theory#The tangent line in geometric problems|formulas]]) is $\dfrac{|y-xy'|}{\sqrt{1+y'^2}}$. Condition: $(y-xy')^2=x^2(1+y'^2)$.
2. **Simplify:** $y^2-2xyy'=x^2$, $y'=\dfrac{y^2-x^2}{2xy}$ — homogeneous.
3. **Substitution** $y=ux$: $xu'=\dfrac{u^2-1}{2u}-u=-\dfrac{1+u^2}{2u}$.
4. **Separate:** $\dfrac{2u\,du}{1+u^2}=-\dfrac{dx}{x}$, $\ln(1+u^2)=-\ln|x|+c$, $1+u^2=\dfrac Cx$, i.e. $x^2+y^2=Cx$.

**Answer:** the circles $x^2+y^2=Cx$ — centred on the axis $Ox$ and passing through the origin.

**Check.** With $y'=\dfrac{y^2-x^2}{2xy}$ the equality of step 1 holds identically; the general integral $\dfrac{x^2+y^2}{x}=C$ is checked with sympy. ✓ Geometrically: for a circle centred at $(R,0)$ the tangent is perpendicular to the radius, and the distance from $O$ to it equals $|x|$.

## Problem 133

**Problem.** For which $\alpha$ and $\beta$ does the substitution $y=z^m$ reduce the equation $y'=ax^{\alpha}+by^{\beta}$ to a homogeneous one?

**Solution.**
1. **Substitution** $y=z^m$: $mz^{m-1}z'=ax^{\alpha}+bz^{m\beta}$, i.e. $z'=\dfrac amx^{\alpha}z^{1-m}+\dfrac bmz^{m\beta-m+1}$.
2. **Homogeneity** ([[Filippov — theory#Generalized homogeneous equations|generalized homogeneous]]): the right-hand side must have dimension zero, i.e. $\alpha+1-m=0$ and $m\beta-m+1=0$.
3. **Solve:** $m=\alpha+1$ and $\beta=\dfrac{m-1}{m}=\dfrac{\alpha}{\alpha+1}$, which for $\alpha\beta\neq0$ is equivalent to $\dfrac1\beta-\dfrac1\alpha=1$.
4. **Examples:** problem 125 ($\alpha=1$, $\beta=\dfrac12$, $m=2$), problem 126 ($\alpha=-2$, $\beta=2$, $m=-1$).

**Answer:** for $\dfrac1\beta-\dfrac1\alpha=1$; then $m=\alpha+1$. (For $a=0$ or $b=0$ the variables separate anyway.)

**Check.** With $m=\alpha+1$, $\beta=\dfrac{\alpha}{\alpha+1}$: $m\beta-m+1=\alpha-\alpha-1+1=0$ and $\dfrac1\beta-\dfrac1\alpha=\dfrac{\alpha+1}{\alpha}-\dfrac1\alpha=1$. ✓

## Problem 134

**Problem.** Let $k_0$ be a root of the equation $f(k)=k$. Show that: 1) if $f'(k_0)<1$, no solution of the equation $y'=f\!\left(\dfrac yx\right)$ touches the line $y=k_0x$ at the origin; 2) if $f'(k_0)>1$, infinitely many solutions touch this line.

**Solution.**
1. **Reduction to $u$.** With $y=ux$ the equation becomes $xu'=g(u)$, where $g(u)=f(u)-u$, $g(k_0)=0$, $g'(k_0)=f'(k_0)-1=\lambda$ ([[Filippov — theory#Rays and integral curves of a homogeneous equation|rays and curves]]).
2. **Touching.** The curve $y=xu(x)$ touches the line $y=k_0x$ at the origin if and only if $u(x)\to k_0$ as $x\to0$: then $\dfrac yx\to k_0$ and $y'=f(u)\to f(k_0)=k_0$.
3. **Behaviour near $k_0$.** Let $f$ be smooth and $\lambda\neq0$. Then $\dfrac{1}{g(u)}=\dfrac{1}{\lambda(u-k_0)}+O(1)$ and, separating the variables, for a solution with $u\neq k_0$
$$\ln|x|=\int\frac{du}{g(u)}=\frac1\lambda\ln|u-k_0|+O(1).$$
4. **Case $\lambda<0$** ($f'(k_0)<1$): as $u\to k_0$ the right-hand side tends to $+\infty$, so $|x|\to\infty$. Hence $u(x)\to k_0$ is possible only as $x\to\infty$, not as $x\to0$ — no solution (except the ray itself) touches the line at the origin.
5. **Case $\lambda>0$** ($f'(k_0)>1$): as $u\to k_0$ the right-hand side tends to $-\infty$, i.e. $x\to0$. Every solution with an initial value of $u$ close enough to $k_0$ tends to $k_0$ as $x\to0$ — there are infinitely many such solutions; approximately $u-k_0\approx C|x|^{\lambda}$.

**Answer:** proved: for $f'(k_0)<1$ there are no touching solutions, for $f'(k_0)>1$ there are infinitely many ($u-k_0\approx C|x|^{f'(k_0)-1}$).

**Check.** The model case $f(u)=k_0+(1+\lambda)(u-k_0)$: the solutions are $y=x\left(k_0+C|x|^{\lambda}\right)$ (checked with sympy). Examples: $xy'=2y$ ($k_0=0$, $f'=2>1$) — all parabolas $y=Cx^2$ touch the axis $Ox$ at the origin; $xy'=-y$ ($f'=-1<1$) — the hyperbolas $y=\dfrac Cx$ do not. ✓

## Problem 135

**Problem.** Sketch the integral curves of the following equations approximately (without solving the equations): a) $y'=\dfrac{y(2y-x)}{x^2}$; b) $y'=\dfrac{2y^2-x^2}{xy}$; c) $y'=\dfrac{2y^3-x^2y}{2x^2y-x^3}$; d\*) $xy'=y+\sqrt{y^2+\dfrac{y^3}{x}}$.

*Hint.* The tangent of the angle between the ray $y=kx$ and an integral curve of the equation $y'=f(y/x)$ crossing it equals $\dfrac{f(k)-k}{1+kf(k)}$.

**Solution** ([[Filippov — theory#Rays and integral curves of a homogeneous equation|rays and curves]]). Why the formula holds: the ray has slope $k=\operatorname{tg}\alpha$, the curve on it has slope $f(k)=\operatorname{tg}\beta$, and $\operatorname{tg}(\beta-\alpha)=\dfrac{\operatorname{tg}\beta-\operatorname{tg}\alpha}{1+\operatorname{tg}\alpha\operatorname{tg}\beta}$. The plan for each equation: find the integral rays ($f(k)=k$), use the sign of $f(k)-k$ to see which way the curves turn, and use $f'(k_0)$ (problem 134) to see whether they touch the rays at the origin. The exact solutions are given only to check the pictures.

**a)** $f(k)=2k^2-k$.
1. $f(k)-k=2k(k-1)$: the integral rays are $y=0$ and $y=x$; relative to the rays the curves turn counterclockwise for $k<0$ and $k>1$, clockwise for $0<k<1$.
2. $f'(k)=4k-1$: $f'(0)=-1<1$ — no curve touches $y=0$ at the origin; $f'(1)=3>1$ — infinitely many curves touch the line $y=x$.
3. The line $x=0$ is an integral curve too. Check: $y=\dfrac{x}{1-Cx^2}$.

**b)** $f(k)=\dfrac{2k^2-1}{k}$.
1. $f(k)-k=\dfrac{k^2-1}{k}$: the integral rays are $y=\pm x$, and also the axis $x=0$.
2. $f'(k)=2+\dfrac{1}{k^2}$, $f'(\pm1)=3>1$ — all curves touch the lines $y=\pm x$ at the origin.
3. The isocline $k=0$: $y=\pm\dfrac{x}{\sqrt2}$. Check: $y^2=x^2+Cx^4$ (figure-of-eight curves for $C<0$).

**c)** $f(k)=\dfrac{k(2k^2-1)}{2k-1}$.
1. $f(k)-k=\dfrac{2k^2(k-1)}{2k-1}$: the integral rays are $y=0$ and $y=x$; on the line $y=\dfrac x2$ the tangents are vertical; the axis $x=0$ is an integral curve.
2. $f'(1)=3>1$ — infinitely many curves touch $y=x$ at the origin. For $k_0=0$ we have $f'(0)=1$ — problem 134 does not apply; since $xu'\approx2u^2$, $u\approx-\dfrac{1}{2\ln|x|}\to0$ — infinitely many curves approach the axis $Ox$ at the origin as well (from one side). Check: $y-x=Cx^2y\,e^{x/y}$.

**d\*)** Domain: $y^2+\dfrac{y^3}{x}\ge0$, i.e. $u\ge-1$, $u=\dfrac yx$.
1. For $x>0$: $f(u)=u+|u|\sqrt{1+u}$; $f(u)-u=|u|\sqrt{1+u}\ge0$ — relative to the rays the curves always turn counterclockwise; the integral rays are $y=0$ and $y=-x$.
2. As $u\to0^+$, $f'=2>1$ — the curves from the region $u>0$ touch $y=0$ at the origin; those from the region $u<0$ ($f'=0<1$) do not. As $u\to-1$ the derivative of $\sqrt{1+u}$ is unbounded: the curves approach the ray $y=-x$ tangentially at points other than $O$ (uniqueness fails there).
3. For $x<0$, $f(u)=u-|u|\sqrt{1+u}$, and the picture is similar, with clockwise turning.
4. Check: $y=\dfrac{4Cx^2}{(1-Cx)^2}$ (on suitable intervals), $y=0$, $y=-x$.

**Answer:** see the figures below.

**Check.** The check solutions of all four parts are verified with sympy by substitution. ✓

![[isoclines-filippov-135a.png]]

![[isoclines-filippov-135b.png]]

![[isoclines-filippov-135c.png]]

![[isoclines-filippov-135d.png]]
