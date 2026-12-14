---
type: test
id: kr1-v3
tags: [test, added-by-claude, ode/first-order]
added_by: claude
status: checked-with-sympy
---
# Test 1 — variant 3

Languages: [[КР1 — вариант 3|RU]] · **EN** · [[Prueba 1 — variante 3|ES]]

> [!info] Solutions by Claude — not from the lectures
> The third variant of test 1 (5 tasks, 4 points each; the scale is in the [[Test 1 — demo version|demo version]]). Every answer is checked with sympy by substituting it into the equation (`python3 scripts/check_solutions.py`). The figures use the same conventions as in the demo version.

See also: [[Test 1 — preparing for the retake]].

## Task 1

**Problem.** Solve the Cauchy problem $(x+2y)\,y'=1$, $y(0)=-1$.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): First-order linear equation, Solving a first-order linear equation.

**Solution.**
1. As an equation for $y(x)$ it is nonlinear, but if we treat $x$ as a function of $y$, then $\dfrac{dx}{dy}=\dfrac{1}{y'}=x+2y$ is the linear equation $x'-x=2y$.
2. Homogeneous: $x'=x$, $x=Ce^{y}$.
3. Variation of the constant: $C'(y)e^{y}=2y$, $C'=2ye^{-y}$, $C=-2(y+1)e^{-y}+C_1$ (by parts).
4. The general solution: $x=C_1e^{y}-2y-2$.
5. The initial condition: the point $x=0$, $y=-1$: $0=C_1e^{-1}+2-2$, whence $C_1=0$.
6. $x=-2y-2$, i.e. $y=-\dfrac x2-1$.

**Answer:** $y=-\dfrac x2-1$ (the general solution of the equation is $x=Ce^{y}-2y-2$).

**Check.** $y'=-\dfrac12$, $x+2y=x-x-2=-2$, $(x+2y)y'=(-2)\cdot\bigl(-\tfrac12\bigr)=1$. ✓ $y(0)=-1$. ✓

> [!warning] What to watch for
> - If $y'$ stands alone and $x$ enters linearly, switch to $x(y)$: $\dfrac{dx}{dy}=\dfrac1{y'}$.
> - The condition $y(0)=-1$ means $x=0$ for $y=-1$; substitute it into $x=x(y)$ exactly like that.
> - The answer to a Cauchy problem is a single curve, without an arbitrary constant.

![[isoclines-kr1-v3-1.png]]

The isoclines $x+2y=\dfrac1k$ are parallel lines with slope $-\dfrac12$. The solution of the Cauchy problem (the point $(0,-1)$) is itself the isocline $k=-\dfrac12$: its slope equals $k$.

## Task 2

**Problem.** Solve the equation $(y^2-2xy)\,dx+x^2\,dy=0$.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Practice 03 — Homogeneous equations (this topic is not in the lectures).

**Solution.**
1. $y'=\dfrac{2xy-y^2}{x^2}=2\dfrac yx-\Bigl(\dfrac yx\Bigr)^2$ is a homogeneous equation. Substitute $y=ux$: $u+xu'=2u-u^2$, i.e. $xu'=u-u^2$.
2. $u=0$ and $u=1$ make the right-hand side vanish, so $y=0$ and $y=x$ are solutions.
3. Otherwise separate: $\dfrac{du}{u(1-u)}=\dfrac{dx}{x}$; since $\dfrac{1}{u(1-u)}=\dfrac1u+\dfrac{1}{1-u}$, we get $\ln\Bigl|\dfrac{u}{1-u}\Bigr|=\ln|x|+c$, i.e. $\dfrac{u}{1-u}=Cx$.
4. $u=\dfrac{Cx}{1+Cx}$, $y=\dfrac{Cx^2}{1+Cx}=\dfrac{x^2}{x+C_1}$, where $C_1=\dfrac1C$.
5. Check the lost ones: $y=x$ is included for $C_1=0$; $y=0$ is not in the formula, so write it separately. In the symmetric form $x=0$ is a solution too ($dx=0$, $x^2dy=0$).

**Answer:** $y=\dfrac{x^2}{x+C}$; $y=0$; and also $x=0$.

**Check.** $y'=\dfrac{2x(x+C)-x^2}{(x+C)^2}=\dfrac{x^2+2Cx}{(x+C)^2}$; $y^2-2xy=\dfrac{x^4-2x^3(x+C)}{(x+C)^2}=-\dfrac{x^4+2Cx^3}{(x+C)^2}=-x^2y'$. ✓

> [!warning] What to watch for
> - The roots of the right-hand side $u-u^2=0$ are lost solutions; check each one: is it contained in the general formula for some $C$?
> - The same equation is the Bernoulli equation $y'-\dfrac2xy=-\dfrac{y^2}{x^2}$; the substitution $z=\dfrac1y$ gives the same answer.

![[isoclines-kr1-v3-2.png]]

Dashed: the integral lines $y=0$, $y=x$ (which are also the isoclines $k=0$ and $k=1$) and $x=0$.

## Task 3

**Problem.** Solve the equation $(2x+y)\,dy=x\,dx-4\ln y\,dy$.

> [!warning] Literal reading and possible typo
> For $y>0$ and $x_0\ne0$, the literal statement gives an Abel equation of the second kind. There is a unique local solution through $(x_0,y_0)$, defined by the integral equation
> $$
> x(y)=x_0+\int_{y_0}^{y}\left(2+\frac{s+4\ln s}{x(s)}\right)ds.
> $$
> Differentiating it recovers the original equation for $x\ne0$. The worked calculation below uses the possible reading with $y\,dx$ in place of $x\,dx$. That equation is linear in $x(y)$.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): First-order linear equation, Solving a first-order linear equation.

**Solution** (for $y\,dx=(2x+y+4\ln y)\,dy$, $y>0$).
1. Take $x=x(y)$ as the unknown: $\dfrac{dx}{dy}=\dfrac{2x}{y}+1+\dfrac{4\ln y}{y}$ is linear in $x$.
2. Homogeneous: $\dfrac{dx}{x}=\dfrac{2\,dy}{y}$, $x=Cy^2$.
3. Variation: $C'y^2=1+\dfrac{4\ln y}{y}$, $C'=\dfrac{1}{y^2}+\dfrac{4\ln y}{y^3}$.
4. By parts ($u=\ln y$, $dv=4y^{-3}dy$, $v=-2y^{-2}$): $\displaystyle\int\frac{4\ln y}{y^3}\,dy=-\frac{2\ln y}{y^2}+\int\frac{2}{y^3}\,dy=-\frac{2\ln y}{y^2}-\frac{1}{y^2}$. So $C=-\dfrac1y-\dfrac{2\ln y}{y^2}-\dfrac1{y^2}+C_1$.
5. $x=C_1y^2-y-2\ln y-1$.

**Answer:** $x=Cy^2-y-2\ln y-1$.

**Check.** $\dfrac{dx}{dy}=2Cy-1-\dfrac2y$; $\dfrac{2x}{y}+1+\dfrac{4\ln y}{y}=2Cy-2-\dfrac{4\ln y}{y}-\dfrac2y+1+\dfrac{4\ln y}{y}=2Cy-1-\dfrac2y$. ✓

![[isoclines-kr1-v3-3.png]]

The figure is for the equation $y\,dx=(2x+y+4\ln y)\,dy$: the integral curves $x=Cy^2-y-2\ln y-1$ (the level curves $\dfrac{x+y+2\ln y+1}{y^2}=C$).

## Task 4

**Problem.** Solve the equation $xy^2\,(xy'+y)=1$.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Integrating factor, Integrating factor method, Exact equation.

**Solution.**
1. Expand the brackets: $x^2y^2y'+xy^3=1$, i.e. $(xy^3-1)\,dx+x^2y^2\,dy=0$. $M'_y=3xy^2\neq N'_x=2xy^2$: not exact.
2. $\dfrac{M'_y-N'_x}{N}=\dfrac{xy^2}{x^2y^2}=\dfrac1x$ depends only on $x$, so there is a factor $\mu(x)$: $\dfrac{\mu'}{\mu}=\dfrac1x$, $\mu=x$.
3. $(x^2y^3-x)\,dx+x^3y^2\,dy=0$: now $M'_y=3x^2y^2=N'_x$.
4. $u=\displaystyle\int x^3y^2\,dy=\frac{x^3y^3}{3}+\varphi(x)$; $u'_x=x^2y^3+\varphi'(x)=x^2y^3-x$, $\varphi=-\dfrac{x^2}{2}$.
5. $\dfrac{x^3y^3}{3}-\dfrac{x^2}{2}=C$. Multiplying by $\mu=x$ could add the extra solution $x=0$, but it does not satisfy the original equation ($0\neq1$).

Shorter: $xy'+y=(xy)'$, and the substitution $z=xy$ gives $\dfrac{z^2}{x}\,z'=1$, $z^2dz=x\,dx$, $\dfrac{z^3}{3}=\dfrac{x^2}{2}+C$, the same answer.

**Answer:** $2x^3y^3-3x^2=C$.

**Check.** Differentiate $2x^3y^3-3x^2=C$: $6x^2y^3+6x^3y^2y'-6x=0\iff x^2y^2y'+xy^3=1\iff xy^2(xy'+y)=1$. ✓

> [!warning] What to watch for
> - Look for $\mu(x)$ with $\dfrac{M'_y-N'_x}{N}$ and for $\mu(y)$ with $\dfrac{N'_x-M'_y}{M}$; the signs and denominators are easy to mix up.
> - After multiplying by $\mu$, check the criterion $M'_y=N'_x$ once more.
> - Check separately the zeros of $\mu$ and the points where $\mu$ is undefined: solutions may have appeared or been lost there.

![[isoclines-kr1-v3-4.png]]

The integral curves are the level curves $2x^3y^3-3x^2=C$; the isocline $k=0$ is the curve $xy^3=1$.

## Task 5

**Problem.** Solve the equation $2y'^2\,(y-xy')=1$.

**Solution.**
1. $y'=p$: $y-xp=\dfrac{1}{2p^2}$, i.e. $y=xp+\dfrac{1}{2p^2}$, a Clairaut equation $y=xp+\psi(p)$.
2. Differentiate with respect to $x$: $p=p+xp'-\dfrac{p'}{p^3}$, i.e. $p'\Bigl(x-\dfrac{1}{p^3}\Bigr)=0$.
3. $p'=0$: $p=C$, and the general solution is the family of lines $y=Cx+\dfrac{1}{2C^2}$.
4. $x=\dfrac1{p^3}$: $p=x^{-1/3}$, $y=x\cdot x^{-1/3}+\dfrac{x^{2/3}}{2}=\dfrac32x^{2/3}$ is the envelope of the family, the singular solution.

**Answer:** $y=Cx+\dfrac{1}{2C^2}$; the singular solution $y=\dfrac32\sqrt[3]{x^2}$ (i.e. $8y^3=27x^2$).

**Check.** The lines: $y'=C$, $y-xy'=\dfrac{1}{2C^2}$, $2C^2\cdot\dfrac{1}{2C^2}=1$. ✓ Singular: $y'=x^{-1/3}$, $y-xy'=\dfrac32x^{2/3}-x^{2/3}=\dfrac12x^{2/3}$, $2x^{-2/3}\cdot\dfrac12x^{2/3}=1$. ✓

> [!warning] What to watch for
> - For a Clairaut equation the general solution comes from replacing $p\to C$, with no integration.
> - The singular solution (the envelope) is required: without it the solution is incomplete. It comes from $x+\psi'(p)=0$ together with the equation itself.
