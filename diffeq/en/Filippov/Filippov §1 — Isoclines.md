---
type: filippov
id: filippov-01
tags: [filippov, added-by-claude, ode/first-order]
added_by: claude
status: checked-with-sympy
---
# Filippov §1 — Isoclines

Languages: [[Филиппов §1 — Изоклины|RU]] · **EN** · [[Filippov §1 — Isoclinas|ES]]

> [!info] Solutions by Claude — A. F. Filippov's problem book
> Problems 1–16 from § 1 of A. F. Filippov's "Problems in Differential Equations". The steps of the solutions link to the [[Filippov — theory|short theory]]. The formulas for the isoclines, the second derivative and the exact solutions (where the equation can be solved) are checked with sympy (`python3 scripts/check_solutions.py`); the figures are drawn by `scripts/build_figures.py`.

Navigation: [[Filippov — contents|contents]] · [[Filippov — theory|theory]] · next: [[Filippov §2 — Separable equations|§2]]

**In problems 1–14, use isoclines to sketch (approximately) the solutions of the given equations.**

The plan is always the same ([[Filippov — theory#Direction field and isoclines|method of isoclines]]): the isoclines $f(x,y)=k$; the isocline $k=0$ and the sign of $y'$; [[Filippov — theory#Extrema and inflection points of solutions|extrema and inflection points]] from the formula $y''=f'_x+f\,f'_y$; special curves, symmetries, behaviour at infinity; the sketch. Where the equation can be solved, the exact solution is given to check the picture.

In the figures: grey strokes are the direction field; coloured lines are isoclines (blue for $k<0$, grey for $k=0$, red for $k>0$); black lines are integral curves; a black dashed line is an isocline or a line that is itself a solution; green dots are the inflection curve $y''=0$.

## Problem 1

**Problem.** $y'=y-x^2$.

**Solution.**
1. **Isoclines** ([[Filippov — theory#Direction field and isoclines|isoclines]]): $y-x^2=k$, i.e. the parabolas $y=x^2+k$ — the parabola $y=x^2$ shifted vertically.
2. **Sign of $y'$.** Above the parabola $y=x^2$ the solutions increase, below it they decrease; $y=x^2$ itself is the isocline $k=0$, where the extrema lie.
3. **Second derivative** ([[Filippov — theory#Extrema and inflection points of solutions|extrema and inflection points]]): $y''=y'-2x=y-x^2-2x$. On the isocline $k=0$ we get $y''=-2x$: minima for $x<0$, maxima for $x>0$. The inflection points lie on the parabola $y=x^2+2x$.
4. **The separating solution.** The equation is [[Filippov — theory#First-order linear equations|linear]]: $y'-y=-x^2$; looking for a polynomial particular solution we find $y=x^2+2x+2$, and the general solution is $y=x^2+2x+2+Ce^{x}$. For $C>0$ the solutions go to $+\infty$, for $C<0$ to $-\infty$; as $x\to-\infty$ all of them approach the parabola $y=x^2+2x+2$.
5. **Sketch** — see the figure.

**Answer:** the isoclines are the parabolas $y=x^2+k$; the minima of solutions lie on the branch $x<0$ of the parabola $y=x^2$, the maxima on the branch $x>0$; the inflection points lie on the parabola $y=x^2+2x$; the solutions $y=x^2+2x+2+Ce^{x}$ are separated by the parabola $y=x^2+2x+2$ (figure).

**Check.** $y=x^2+2x+2+Ce^{x}$: $y'=2x+2+Ce^{x}=y-x^2$. ✓ On the parabola $y=x^2+k$: $f=x^2+k-x^2=k$. ✓

![[isoclines-filippov-01.png]]

## Problem 2

**Problem.** $2(y+y')=x+3$.

**Solution.**
1. **Isoclines:** $y'=\dfrac{x+3}{2}-y=k$, i.e. the parallel lines $y=\dfrac{x+3}{2}-k$ of slope $\dfrac12$.
2. **An isocline that is a solution.** For $k=\dfrac12$ the isocline $y=\dfrac x2+1$ has slope $\dfrac12=k$, so it is an integral curve itself ([[Filippov — theory#Direction field and isoclines|step 3 of the method]]).
3. **Second derivative:** $y''=\dfrac12-y'=y-\dfrac x2-1$. Above the line $y=\dfrac x2+1$ the solutions are convex, below it concave. On the isocline $k=0$, i.e. $y=\dfrac{x+3}{2}$, $y''=\dfrac12>0$ — minima only. There are no inflection points: $y''=0$ only on the solution $y=\dfrac x2+1$ itself, and the other solutions do not cross it ([[Filippov — theory#Existence and uniqueness|uniqueness]]).
4. **Exact solution** (the equation is linear): $y=\dfrac x2+1+Ce^{-x}$; as $x\to+\infty$ all solutions approach the line $y=\dfrac x2+1$.

**Answer:** the isoclines are the lines $y=\dfrac{x+3}{2}-k$; the line $y=\dfrac x2+1$ is a solution and the asymptote of all solutions as $x\to+\infty$; the solutions above it have a minimum, those below increase monotonically (figure).

**Check.** $y=\dfrac x2+1+Ce^{-x}$: $2(y+y')=2\left(\dfrac x2+1+Ce^{-x}+\dfrac12-Ce^{-x}\right)=x+3$. ✓

![[isoclines-filippov-02.png]]

## Problem 3

**Problem.** $y'=\dfrac{x^2+y^2}{2}-1$.

**Solution.**
1. **Isoclines:** $\dfrac{x^2+y^2}{2}-1=k$, i.e. the circles $x^2+y^2=2(k+1)$ centred at the origin, $k\ge-1$; for $k=-1$ it is the point $O$.
2. **Sign of $y'$.** The isocline $k=0$ is the circle $x^2+y^2=2$: inside it the solutions decrease, outside they increase; the smallest slope $-1$ is at $O$.
3. **Second derivative:** $y''=x+y\,y'=x+y\left(\dfrac{x^2+y^2}{2}-1\right)$. On the circle $x^2+y^2=2$ we have $y''=x$: minima for $x>0$, maxima for $x<0$. The inflection points lie on the curve $x+\dfrac{y(x^2+y^2-2)}{2}=0$ through $O$.
4. **Symmetry:** $f(-x,-y)=f(x,y)$, so together with $y=\varphi(x)$ the function $y=-\varphi(-x)$ is a solution — the picture is symmetric about $O$.
5. **At infinity:** for large $|y|$ we have $y'\ge\dfrac{y^2}{2}-1$, so the solutions run off to infinity at a finite $x$: to the right to $+\infty$, to the left to $-\infty$. (It is a Riccati equation and cannot be solved by quadratures.)

**Answer:** the isoclines are the concentric circles $x^2+y^2=2(k+1)$; the solutions decrease inside the disc $x^2+y^2<2$ and increase outside it; the maxima of solutions lie on the left half and the minima on the right half of the circle $x^2+y^2=2$; the picture is symmetric about $O$, and the solutions go to $\pm\infty$ at finite $x$ (figure).

**Check.** On the circle $x^2+y^2=2(k+1)$: $f=\dfrac{2(k+1)}{2}-1=k$. ✓ Second derivative: $f'_x+f\,f'_y=x+y\,f$. ✓

![[isoclines-filippov-03.png]]

## Problem 4

**Problem.** $(y^2+1)\,y'=y-x$.

**Solution.**
1. **Isoclines:** $\dfrac{y-x}{y^2+1}=k$, i.e. $x=y-k(y^2+1)$ — parabolas with a horizontal axis (opening to the left for $k>0$, to the right for $k<0$); for $k=0$ the line $y=x$.
2. **Sign of $y'$:** above the line $y=x$ the solutions increase, below it they decrease.
3. **Second derivative:** $y''=f'_x+f\,f'_y=-\dfrac{1}{1+y^2}+\dfrac{(y-x)(1-y^2+2xy)}{(1+y^2)^3}$. On the line $y=x$ we have $y''=-\dfrac1{1+x^2}<0$ — all extrema are maxima.
4. **Each solution has one maximum.** On the line $y=x$ a solution has slope $0$ and the line has slope $1$, so the solutions cross it only from above to below (from left to right), i.e. at most once. They do cross it: as $x\to-\infty$ a solution lies above the line, as $x\to+\infty$ below it.
5. **At infinity:** for $|x|\to\infty$ we have $(y^2+1)\,y'\approx-x$, so $\dfrac{y^3}{3}\approx-\dfrac{x^2}{2}$ and $y\approx-\sqrt[3]{\dfrac{3x^2}{2}}$: both ends go down.

**Answer:** the isoclines are the parabolas $x=y-k(y^2+1)$; every solution is defined on the whole line, has exactly one maximum (on the line $y=x$) and goes to $-\infty$ as $x\to\pm\infty$, roughly like $-\sqrt[3]{\dfrac{3x^2}{2}}$ (figure).

**Check.** On the parabola $x=y-k(y^2+1)$: $\dfrac{y-x}{y^2+1}=\dfrac{k(y^2+1)}{y^2+1}=k$. ✓

![[isoclines-filippov-04.png]]

## Problem 5

**Problem.** $yy'+x=0$.

**Solution.**
1. **Isoclines:** $-\dfrac xy=k$, i.e. the lines $y=-\dfrac xk$ through the origin.
2. **Geometry of the field.** The isocline has slope $-\dfrac1k$ and the field on it has slope $k$: their product is $-1$. The field is perpendicular to the radii, so the integral curves are circles centred at $O$.
3. **Extrema:** the isocline $k=0$ is the axis $x=0$; $y''=-\dfrac{x^2+y^2}{y^3}$: maxima for $y>0$, minima for $y<0$. On the axis $Ox$ the field is vertical.
4. **Exact solution** ([[Filippov — theory#Separable equations|separation of variables]]): $y\,dy+x\,dx=0$, $x^2+y^2=C$.

**Answer:** the circles $x^2+y^2=C$ (as functions, the semicircles $y=\pm\sqrt{C-x^2}$) (figure).

**Check.** $y=\sqrt{C^2-x^2}$: $yy'=\sqrt{C^2-x^2}\cdot\dfrac{-x}{\sqrt{C^2-x^2}}=-x$. ✓

![[isoclines-filippov-05.png]]

## Problem 6

**Problem.** $xy'=2y$.

**Solution.**
1. **Isoclines:** $\dfrac{2y}{x}=k$, i.e. the lines $y=\dfrac{kx}{2}$ through the origin ([[Filippov — theory#Rays and integral curves of a homogeneous equation|the isoclines of a homogeneous equation are rays]]).
2. **Isoclines that are solutions:** the slope $\dfrac k2$ of the line equals $k$ only for $k=0$ — the axis $y=0$ is a solution. The curves cross the other rays more steeply than the rays (twice the slope).
3. **Second derivative:** $y''=\dfrac{2y}{x^2}$ — convex for $y>0$, concave for $y<0$; no extrema except at the origin.
4. **Exact solution:** $\dfrac{dy}{y}=\dfrac{2\,dx}{x}$, $y=Cx^2$; in the symmetric form $x\,dy-2y\,dx=0$ the line $x=0$ is a solution as well.

**Answer:** the parabolas $y=Cx^2$ (all tangent to the axis $Ox$ at the origin) and the line $x=0$ (figure).

**Check.** $x\cdot2Cx=2Cx^2$. ✓

![[isoclines-filippov-06.png]]

## Problem 7

**Problem.** $xy'+y=0$.

**Solution.**
1. **Isoclines:** $-\dfrac yx=k$, i.e. the lines $y=-kx$ through the origin.
2. **Isoclines that are solutions:** the slope $-k$ of the line equals $k$ only for $k=0$ — the axis $y=0$ is a solution. On the other rays the slope of the curve is opposite to the slope of the ray.
3. **Second derivative:** $y''=\dfrac{2y}{x^2}$: convex above the axis $Ox$, concave below it; no extrema.
4. **Exact solution:** $x\,dy+y\,dx=d(xy)=0$, $xy=C$; the line $x=0$ is a solution too.

**Answer:** the hyperbolas $xy=C$ (with the coordinate axes as asymptotes) and the axes $y=0$, $x=0$ (figure).

**Check.** $y=\dfrac Cx$: $xy'+y=-\dfrac Cx+\dfrac Cx=0$. ✓

![[isoclines-filippov-07.png]]

## Problem 8

**Problem.** $y'+y=(x-y')^3$.

**Solution.**
1. **The field is defined everywhere.** For fixed $x$, $y$ the function $p+y-(x-p)^3$ is strictly increasing in $p$ (its derivative is $1+3(x-p)^2>0$) and takes all values, so the equation has exactly one solution $y'=p$.
2. **Isoclines** ([[Filippov — theory#Direction field and isoclines|for $F(x,y,y')=0$]]): $k+y=(x-k)^3$, i.e. the cubic parabolas $y=(x-k)^3-k$ — the curve $y=x^3$ shifted by the vector $(k,-k)$.
3. **Sign of $y'$.** The isocline $k=0$ is the curve $y=x^3$. Above it $y'<0$, below it $y'>0$.
4. **Second derivative** ([[Filippov — theory#Extrema and inflection points of solutions|for $F(x,y,y')=0$]]): differentiating the equation, $y''+y'=3(x-y')^2(1-y'')$, so $y''=\dfrac{3(x-y')^2-y'}{1+3(x-y')^2}$. On the curve $y=x^3$ we have $y'=0$ and $y''=\dfrac{3x^2}{1+3x^2}>0$ for $x\neq0$ — minima; at $O$ $y''=0$, but the solution has a minimum there too ($y\approx\dfrac{x^4}{4}$).
5. **Inflection points:** $3(x-y')^2=y'$. With $x-y'=q$ we get the parametric curve $x=3q^2+q$, $y=q^3-3q^2$ (two branches that leave the point $O$ and go down and to the right).
6. **Shape of the solutions.** The solutions cross the curve $y=x^3$ only from above to below, i.e. once — at the minimum; as $|x|\to\infty$ they grow roughly like $\dfrac{x^2}{2}$.

**Answer:** the isoclines are $y=(x-k)^3-k$; every solution has a single minimum on the curve $y=x^3$ and grows at both ends (figure).

**Check.** On the curve $y=(x-k)^3-k$ with $y'=k$: $k+(x-k)^3-k=(x-k)^3$. ✓ The formula for $y''$ is checked by implicit differentiation in sympy. ✓

![[isoclines-filippov-08.png]]

## Problem 9

**Problem.** $y'=x-e^{y}$.

**Solution.**
1. **Isoclines:** $x-e^{y}=k$, i.e. the logarithmic curves $y=\ln(x-k)$, $x>k$ — the curve $y=\ln x$ shifted along the axis $Ox$.
2. **Sign of $y'$.** The isocline $k=0$ is the curve $y=\ln x$. Below it the solutions increase, above it (and for all $x\le0$) they decrease.
3. **Second derivative:** $y''=1-e^{y}y'=1-e^{y}(x-e^{y})$. On the curve $y=\ln x$ we have $y''=1>0$ — minima only. Inflection points: $e^{y}(x-e^{y})=1$, i.e. $x=e^{y}+e^{-y}$ — a curve to the right of the line $x=2$.
4. **At infinity.** As $x\to+\infty$ the solutions approach the curve $y=\ln x$ from below. To the left: for large $y$ the equation is close to $y'=-e^{y}$, and the solution goes to $+\infty$ at a finite $x$ (a vertical asymptote).
5. **Exact solution** (to check the picture): the substitution $u=e^{-y}$ gives the [[Filippov — theory#First-order linear equations|linear equation]] $u'=-e^{-y}y'=1-xu$, so $u=e^{-x^2/2}\left(C+\displaystyle\int_0^x e^{t^2/2}\,dt\right)$ and $y=-\ln u$. The vertical asymptote is where $u=0$.

**Answer:** the isoclines are $y=\ln(x-k)$; every solution comes down from a vertical asymptote, has a minimum on the curve $y=\ln x$ and approaches it from below as $x\to+\infty$; the inflection points lie on the curve $x=e^{y}+e^{-y}$ (figure).

**Check.** On the curve $y=\ln(x-k)$: $f=x-(x-k)=k$. ✓ For $u$ from step 5: $u'=-xu+1$, and $y'=-\dfrac{u'}{u}=x-\dfrac1u=x-e^{y}$. ✓

![[isoclines-filippov-09.png]]

## Problem 10

**Problem.** $y(y'+x)=1$.

**Solution.**
1. **Isoclines:** $y'=\dfrac1y-x=k$, i.e. the hyperbolas $y=\dfrac{1}{x+k}$ — the hyperbola $y=\dfrac1x$ shifted along the axis $Ox$.
2. **A special line.** On the axis $Ox$ the field is vertical: in the symmetric form $y\,dy=(1-xy)\,dx$, for $y=0$ we get $dx=0$. Integral curves reach the axis $Ox$ with a vertical tangent and pass from the upper half-plane to the lower one, turning back: near the axis $x\approx x_0+\dfrac{y^2}{2}$.
3. **Second derivative:** $y''=-\dfrac{y'}{y^2}-1=-\dfrac{1/y-x}{y^2}-1$. On the isocline $k=0$ (the hyperbola $y=\dfrac1x$) $y''=-1$ — maxima only. Inflection points: $\dfrac1y-x=-y^2$, i.e. $x=y^2+\dfrac1y$.
4. **Behaviour.** In the upper half-plane a solution starts on the axis $Ox$, rises to a maximum on the branch $y=\dfrac1x$, $x>0$, and approaches this branch from above as $x\to+\infty$. In the lower half-plane the solutions go down as $|x|\to\infty$, $y\approx-\dfrac{x^2}{2}$; those that cross the branch $y=\dfrac1x$, $x<0$, have a maximum on it.

**Answer:** the isoclines are the hyperbolas $y=\dfrac1{x+k}$; integral curves cross the axis $Ox$ vertically, turning back; the maxima lie on the hyperbola $y=\dfrac1x$; the inflection points lie on the curve $x=y^2+\dfrac1y$ (figure).

**Check.** On the hyperbola $y=\dfrac{1}{x+k}$ with $y'=k$: $y(k+x)=1$. ✓ On the curve $x=y^2+\dfrac1y$: $-\dfrac{1/y-x}{y^2}-1=-\dfrac{-y^2}{y^2}-1=0$. ✓

![[isoclines-filippov-10.png]]

## Problem 11

**Problem.** $y'=\dfrac{y-3x}{x+3y}$.

**Solution.**
1. **Type:** a [[Filippov — theory#Homogeneous equations|homogeneous equation]], $f(u)=\dfrac{u-3}{1+3u}$, $u=\dfrac yx$. The isoclines are the lines $y=mx$ with $\dfrac{m-3}{1+3m}=k$, i.e. $y=\dfrac{k+3}{1-3k}\,x$; $k=0$ gives the line $y=3x$ (extrema), $k=\infty$ the line $x+3y=0$ (vertical tangents).
2. **Angle with the rays** ([[Filippov — theory#Rays and integral curves of a homogeneous equation|formula for rays]]): $\operatorname{tg}\theta=\dfrac{f(m)-m}{1+m\,f(m)}=\dfrac{-3(1+m^2)}{1+m^2}=-3$ — the same for all rays. Curves crossing all rays at a constant angle are logarithmic spirals.
3. **Exact solution:** $xu'=f(u)-u=-\dfrac{3(1+u^2)}{1+3u}$, $\dfrac{(1+3u)\,du}{1+u^2}=-\dfrac{3\,dx}{x}$, $\operatorname{arctg}u+\dfrac32\ln(1+u^2)=-3\ln|x|+C$, i.e. $\operatorname{arctg}\dfrac yx+\dfrac32\ln(x^2+y^2)=C$. In polar coordinates $\varphi+3\ln r=C$, $r=Ce^{-\varphi/3}$.

**Answer:** the logarithmic spirals $r=Ce^{-\varphi/3}$, winding counterclockwise onto the origin (figure).

**Check.** $d\left(\operatorname{arctg}\dfrac yx+\dfrac32\ln(x^2+y^2)\right)=\dfrac{x\,dy-y\,dx+3x\,dx+3y\,dy}{x^2+y^2}=\dfrac{(x+3y)\,dy-(y-3x)\,dx}{x^2+y^2}=0$ by the equation. ✓

![[isoclines-filippov-11.png]]

## Problem 12

**Problem.** $y'=\dfrac{y}{x+y}$.

**Solution.**
1. **Isoclines** (the equation is homogeneous): $y=mx$, $\dfrac{m}{1+m}=k$, i.e. $y=\dfrac{k}{1-k}\,x$; $k=0$ gives the axis $y=0$, $k=1$ the axis $x=0$, $k=\infty$ the line $x+y=0$.
2. **Angle with the rays:** $\operatorname{tg}\theta=\dfrac{f(m)-m}{1+m\,f(m)}=-\dfrac{m^2}{1+m+m^2}\le0$: the curves turn clockwise relative to the rays; there is only one integral ray, the axis $y=0$ (which is a solution).
3. **Second derivative:** $y''=-\dfrac{y^2}{(x+y)^3}$ — convex for $x+y<0$, concave for $x+y>0$; no inflection points.
4. **Exact solution:** $x(y)$ is more convenient: $\dfrac{dx}{dy}=\dfrac{x+y}{y}=\dfrac xy+1$ is a [[Filippov — theory#First-order linear equations|linear equation]], $x=y(\ln|y|+C)$. All these curves are tangent to the axis $Ox$ at the origin ($\dfrac{dx}{dy}\to-\infty$ as $y\to0$).

**Answer:** $x=y(\ln|y|+C)$ and $y=0$ (figure).

**Check.** $x'_y=\ln|y|+C+1=\dfrac{x}{y}+1$, i.e. $y'=\dfrac{y}{x+y}$. ✓

![[isoclines-filippov-12.png]]

## Problem 13

**Problem.** $x^2+y^2y'=1$.

**Solution.**
1. **Isoclines:** $y'=\dfrac{1-x^2}{y^2}=k$, i.e. $x^2+ky^2=1$: ellipses for $k>0$, hyperbolas for $k<0$, the lines $x=\pm1$ for $k=0$. All isoclines pass through the points $(\pm1,0)$.
2. **The sign of $y'$** is the sign of $1-x^2$: in the strip $|x|<1$ the solutions increase, outside it they decrease. On the axis $Ox$ the field is vertical.
3. **Second derivative:** $y''=-\dfrac{2x}{y^2}-\dfrac{2(1-x^2)^2}{y^5}$. On the line $x=1$ we have $y''=-\dfrac{2}{y^2}<0$ — maxima; on the line $x=-1$ minima. The inflection points lie on the curve $xy^3+(1-x^2)^2=0$ and at the points of the axis $Ox$ (where the tangent is vertical and $y''$ changes sign).
4. **Exact solution** ([[Filippov — theory#Separable equations|separation of variables]]): $y^2\,dy=(1-x^2)\,dx$, $y^3=3x-x^3+C$.
5. **Singular points** $(\pm1,0)$: there the equation holds for any $y'$. Curves with a cusp pass through them: $y^3=-(x+1)^2(x-2)$ (for $C=2$) and $y^3=-(x-1)^2(x+2)$ (for $C=-2$).

**Answer:** $y=\sqrt[3]{3x-x^3+C}$ (figure).

**Check.** $3y^2y'=3-3x^2$, i.e. $x^2+y^2y'=1$. ✓

![[isoclines-filippov-13.png]]

## Problem 14

**Problem.** $(x^2+y^2)\,y'=4x$.

**Solution.**
1. **Isoclines:** $\dfrac{4x}{x^2+y^2}=k$, i.e. the circles $\left(x-\dfrac2k\right)^2+y^2=\dfrac{4}{k^2}$ through the origin, centred on the axis $Ox$; $k=0$ gives the axis $x=0$.
2. **The sign of $y'$** is the sign of $x$: on the left the solutions decrease, on the right they increase, and they have minima on the axis $Oy$.
3. **Second derivative:** $y''=\dfrac{4(y^2-x^2)}{(x^2+y^2)^2}-\dfrac{32x^2y}{(x^2+y^2)^3}$; on the axis $Oy$ $y''=\dfrac{4}{y^2}>0$ (minima); the inflection points lie on the curve $(y^2-x^2)(x^2+y^2)=8x^2y$.
4. **Symmetry:** $f(-x,y)=-f(x,y)$, so together with $y=\varphi(x)$ the function $y=\varphi(-x)$ is a solution — the picture is symmetric about the axis $Oy$. As $|x|\to\infty$ we have $y'\approx\dfrac4x$, and the solutions grow slowly, like $4\ln|x|$.
5. **Exact solution:** with $t=x^2$ the equation $(t+y^2)\,dy=2\,dt$ is [[Filippov — theory#First-order linear equations|linear]] in $t(y)$: $\dfrac{dt}{dy}-\dfrac t2=\dfrac{y^2}{2}$, so $t=Ce^{y/2}-y^2-4y-8$, i.e. $(x^2+y^2+4y+8)\,e^{-y/2}=C$.

**Answer:** $(x^2+y^2+4y+8)\,e^{-y/2}=C$ — curves symmetric about the axis $Oy$ with a minimum on it (figure).

**Check.** For $U=(x^2+y^2+4y+8)e^{-y/2}$: $U'_x=2xe^{-y/2}$, $U'_y=-\dfrac12(x^2+y^2)e^{-y/2}$; the equation $U'_x\,dx+U'_y\,dy=0$ is equivalent to $(x^2+y^2)\,dy=4x\,dx$. ✓

![[isoclines-filippov-14.png]]

## Problem 15

**Problem.** Write an equation of the locus of points $(x,y)$ that are maxima or minima of solutions of the equation $y'=f(x,y)$. How can one tell the maxima from the minima?

**Solution.**
1. At an extremum of a solution $y'=0$, and $y'=f(x,y)$, so the extrema lie on the isocline $f(x,y)=0$.
2. Along a solution $y''=f'_x+f\,f'_y$ ([[Filippov — theory#Extrema and inflection points of solutions|extrema and inflection points]]); on the curve $f=0$ this is $y''=f'_x$.
3. If $f'_x<0$, it is a maximum; if $f'_x>0$, a minimum. Without derivatives: if $f$ changes sign from $+$ to $-$ when crossing the curve $f=0$ from left to right, it is a maximum; from $-$ to $+$, a minimum.
4. If $f'_x=0$ at a point of the curve $f=0$, higher derivatives are needed (as at the point $O$ in problem 8). If the curve $f=0$ is itself a solution (problems 6, 7: $y=0$), there are no extrema on it.

**Answer:** $f(x,y)=0$; a maximum where $f'_x(x,y)<0$, a minimum where $f'_x(x,y)>0$.

**Check.** For $y'=y-x^2$ (problem 1): on $y=x^2$ we have $y''=y-x^2-2x=-2x$. ✓ For $y'=x-e^{y}$ (problem 9): on $y=\ln x$ we have $y''=1$. ✓

## Problem 16

**Problem.** Write an equation of the locus of inflection points of the graphs of solutions of the equations…

The statement in the list we received breaks off here; below are the general answer and its application to the equations of problems 1–14.

**Solution.**
1. At an inflection point $y''=0$ and changes sign. Along a solution $y''=f'_x+f\,f'_y$, so the inflection points lie on the curve $f'_x+f\,f'_y=0$ ([[Filippov — theory#Extrema and inflection points of solutions|extrema and inflection points]]).
2. If this curve is itself an integral curve, there are no inflection points: the other solutions do not cross it, and on it $y''$ does not change sign.
3. For an equation $F(x,y,y')=0$ use $-\dfrac{F'_x+F'_y\,y'}{F'_{y'}}$ instead of $f'_x+f\,f'_y$.

| Problem | Equation | Inflection curve |
|---|---|---|
| 1 | $y'=y-x^2$ | $y=x^2+2x$ |
| 2 | $2(y+y')=x+3$ | none: $y=\dfrac x2+1$ is a solution itself |
| 3 | $y'=\dfrac{x^2+y^2}{2}-1$ | $x+\dfrac{y(x^2+y^2-2)}{2}=0$ |
| 4 | $(y^2+1)\,y'=y-x$ | $(y-x)(1-y^2+2xy)=(1+y^2)^2$ |
| 5 | $yy'+x=0$ | none: $y''=-\dfrac{x^2+y^2}{y^3}\neq0$ |
| 6 | $xy'=2y$ | none: $y''=0$ only on the solution $y=0$ |
| 7 | $xy'+y=0$ | none: $y''=0$ only on the solution $y=0$ |
| 8 | $y'+y=(x-y')^3$ | $3(x-y')^2=y'$, i.e. $x=3q^2+q$, $y=q^3-3q^2$ |
| 9 | $y'=x-e^{y}$ | $x=e^{y}+e^{-y}$ |
| 10 | $y(y'+x)=1$ | $x=y^2+\dfrac1y$ |
| 11 | $y'=\dfrac{y-3x}{x+3y}$ | none (spirals) |
| 12 | $y'=\dfrac{y}{x+y}$ | none: $y''=-\dfrac{y^2}{(x+y)^3}$ |
| 13 | $x^2+y^2y'=1$ | $xy^3+(1-x^2)^2=0$ and the points of the axis $Ox$ |
| 14 | $(x^2+y^2)\,y'=4x$ | $(y^2-x^2)(x^2+y^2)=8x^2y$ |

**Answer:** $f'_x(x,y)+f(x,y)\,f'_y(x,y)=0$ (the points where this quantity changes sign); for the equations of problems 1–14 see the table.

**Check.** The general formula and rows 1, 2, 9, 13 of the table are checked with sympy: $f'_x+f\,f'_y$ vanishes on the curves given. ✓
