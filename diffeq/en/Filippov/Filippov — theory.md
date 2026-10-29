---
type: filippov-theory
id: filippov-theory
tags: [filippov, added-by-claude, ode/first-order-methods]
added_by: claude
---
# Filippov — theory

Languages: [[Филиппов — теория|RU]] · **EN** · [[Filippov — teoría|ES]]

> [!info] Summary by Claude — not from the lectures
> A short theory for the solved problems from A. F. Filippov's problem book: only what the solutions need, in my own words. The steps of the solutions link to the sections of this note. The full theory with proofs is in the course knowledge base (the other branches of this repository).

Navigation: [[Filippov — contents|contents]] · [[Filippov §1 — Isoclines|§1]] · [[Filippov §2 — Separable equations|§2]] · [[Filippov §4 — Homogeneous equations|§4]] · [[Filippov §5 — First-order linear equations|§5]] · [[Filippov §6 — Exact equations and integrating factors|§6]]

## Direction field and isoclines

The equation $y'=f(x,y)$ assigns to every point $(x,y)$ a direction with slope $f(x,y)$ — the **direction field**. An integral curve is tangent to the field at each of its points.

An **isocline** is a curve $f(x,y)=k$: along it the slope of the field is the same and equals $k$. To sketch the solutions:
1. Draw several isoclines and, on each one, short strokes of slope $k$.
2. Mark the isocline $k=0$ (horizontal tangents) and the curves where $f=\infty$ (vertical tangents).
3. Look for isoclines that are integral curves themselves: a straight isocline $y=ax+b$ with $k=a$ is a solution.
4. Find where $y'>0$ (solutions increase) and where $y'<0$ (they decrease), where the extrema and inflection points lie (see [[#Extrema and inflection points of solutions]]), and whether the field has symmetries.
5. Draw curves tangent to the strokes, remembering [[#Existence and uniqueness|uniqueness]]: where it holds, integral curves do not cross.

If the equation is not solved for $y'$, $F(x,y,y')=0$, the isoclines are the curves $F(x,y,k)=0$.

## Extrema and inflection points of solutions

Let $f$ be differentiable. Along a solution $y'=f(x,y)$, hence
$$y''=f'_x+f'_y\,y'=f'_x+f\,f'_y.$$
- The **extrema** of solutions lie on the isocline $f(x,y)=0$. At such a point $y''=f'_x$: for $f'_x<0$ it is a maximum, for $f'_x>0$ a minimum (for $f'_x=0$ higher derivatives are needed).
- The **inflection points** lie on the curve $f'_x+f\,f'_y=0$, where $y''$ changes sign. If this curve is itself an integral curve, it gives no inflection points: the other solutions do not cross it.
- For an equation $F(x,y,y')=0$: $y''=-\dfrac{F'_x+F'_y\,y'}{F'_{y'}}$.

## Separable equations

The form $y'=f(x)\,g(y)$ or $M_1(x)M_2(y)\,dx+N_1(x)N_2(y)\,dy=0$.

1. Divide by $g(y)$ (respectively by $N_1(x)M_2(y)$): $\dfrac{dy}{g(y)}=f(x)\,dx$ — the variables are separated.
2. Integrate: $\displaystyle\int\frac{dy}{g(y)}=\int f(x)\,dx+C$ — the general integral.
3. Check whether solutions were lost in the division (see [[#Lost and singular solutions]]).
4. In a Cauchy problem, substitute the initial condition and find $C$.

It pays to write the constant in the form that simplifies the answer: $\ln|y|=\ln|x|+\ln C$ instead of $\ln|y|=\ln|x|+C$.

## Lost and singular solutions

Dividing by an expression that can vanish loses solutions.
- The roots $y=b$ of $g(b)=0$ are constant solutions of $y'=f(x)g(y)$. Check them separately: often they are included in the general answer for $C=0$ (or after renaming the constant); otherwise list them separately.
- In the symmetric form $M\,dx+N\,dy=0$ also check the lines $x=a$: the line $x=a$ is an integral curve if $N(a,y)\equiv0$ (then $dx=0$ and the equation holds).
- A **singular solution** is a solution at every point of which uniqueness fails (another solution passes through the point). Example: $y'=3\sqrt[3]{y^2}$ and $y=0$ (problem 55).

## Existence and uniqueness

**Theorem.** If $f(x,y)$ and $f'_y(x,y)$ are continuous in a domain $D$, then exactly one solution of the Cauchy problem $y'=f(x,y)$, $y(x_0)=y_0$ passes through every point $(x_0,y_0)\in D$ (on some interval around $x_0$).

Consequences:
- in such a domain integral curves neither cross nor touch each other;
- if $f'_y$ is unbounded near a point (like that of $\sqrt[3]{y^2}$ at $y=0$), uniqueness may fail: several solutions pass through the point, and solutions can be "glued".

## Reduction to a separable equation by substitution

The substitution $z=ax+by+c$ turns the equation $y'=f(ax+by+c)$ into a separable one:
$$z'=a+b\,y'=a+b\,f(z),\qquad \frac{dz}{a+b\,f(z)}=dx.$$
The roots $a+b\,f(z_0)=0$ give straight-line solutions $ax+by+c=z_0$.

The same trick works when the equation contains a single combination, such as $y-x$ or $x+2y$ (problems 62–65), and when a substitution $z=\varphi(y)$ makes the equation separable (problem 67: $z=y^3$).

## Homogeneous equations

An equation $y'=f\!\left(\dfrac yx\right)$ is called **homogeneous**. So is an equation $M\,dx+N\,dy=0$ where $M$ and $N$ are homogeneous functions of the same degree: $M(tx,ty)=t^mM(x,y)$, $N(tx,ty)=t^mN(x,y)$.

1. Substitute $y=ux$, $y'=u+xu'$: $u+xu'=f(u)$, i.e. $x\,u'=f(u)-u$ — the variables separate: $\dfrac{du}{f(u)-u}=\dfrac{dx}{x}$.
2. The roots $f(u_0)=u_0$ give ray solutions $y=u_0x$ — check whether they were lost.
3. Check the line $x=0$ (we divided by $x$) in the symmetric form.
4. Return to $y$: $u=\dfrac yx$.

Sometimes $x=vy$ is more convenient (when $\dfrac xy$ is easier to express).

## Equations reducible to homogeneous ones

$$y'=f\!\left(\frac{a_1x+b_1y+c_1}{a_2x+b_2y+c_2}\right).$$
- If the lines $a_1x+b_1y+c_1=0$ and $a_2x+b_2y+c_2=0$ meet at a point $(x_0,y_0)$, the shift $x=X+x_0$, $y=Y+y_0$ removes the free terms — the result is a homogeneous equation for $Y(X)$.
- If the lines are parallel ($a_1b_2=a_2b_1$), then $a_2x+b_2y$ is proportional to $a_1x+b_1y$, and the substitution $z=a_1x+b_1y$ gives a [[#Reduction to a separable equation by substitution|separable equation]].
- The same shift helps when the fractions in the equation have a common denominator of the form $x-x_0$ (problems 119, 120).

## Generalized homogeneous equations

An equation is **generalized homogeneous** if the substitution $y=z^m$ makes it homogeneous. The number $m$ is found as follows: give $x$ and $dx$ the dimension $1$, $y$ and $dy$ the dimension $m$ (then $y'$ has dimension $m-1$), and require all terms of the equation to have the same dimension.

Once $m$ is known, it is convenient to substitute $y=u\,x^m$ directly: it is equivalent to $y=z^m$, $z=vx$ with $u=v^m$, and the variables separate at once. If no suitable $m$ exists, the equation is not generalized homogeneous.

## Rays and integral curves of a homogeneous equation

For $y'=f\!\left(\dfrac yx\right)$ the direction of the field along a ray $y=kx$ is constant, so the isoclines are rays. The tangent of the angle from the ray $y=kx$ to an integral curve crossing it is
$$\operatorname{tg}\theta=\frac{f(k)-k}{1+k\,f(k)}$$
(the tangent of a difference of angles: the ray has slope $k$, the curve has slope $f(k)$).
- If $f(k_0)=k_0$, the ray $y=k_0x$ is an integral curve.
- The sign of $f(k)-k$ shows which way the curves turn relative to the rays.
- Near such a ray $x\,u'=f(u)-u\approx\lambda\,(u-k_0)$, where $\lambda=f'(k_0)-1$, i.e. $u-k_0\approx C|x|^{\lambda}$. For $f'(k_0)>1$ infinitely many solutions touch the ray at the origin, for $f'(k_0)<1$ none does (problem 134).

## First-order linear equations

$$y'+p(x)\,y=q(x).$$
**Variation of the constant.**
1. Solve the homogeneous equation $y'+p(x)\,y=0$: $y=C\,e^{-\int p\,dx}$.
2. Let $C=C(x)$ and substitute: $C'(x)\,e^{-\int p\,dx}=q(x)$ (the terms with $C$ always cancel — a check of the algebra).
3. Find $C(x)=\displaystyle\int q\,e^{\int p\,dx}\,dx+C_1$.
4. The answer $y=e^{-\int p\,dx}\Bigl(C_1+\displaystyle\int q\,e^{\int p\,dx}\,dx\Bigr)$: the general solution of the homogeneous equation plus a particular solution of the inhomogeneous one.

Other tools:
- an **integrating factor** $\mu=e^{\int p\,dx}$: $(\mu y)'=\mu q$;
- **linear in $x$**: if $x$ enters the equation linearly, switch to the function $x(y)$, $\dfrac{dx}{dy}=\dfrac{1}{y'}$ (problems 145–150);
- solutions of a linear equation exist on the whole interval where $p$ and $q$ are continuous and are never lost: we do not divide by $y$.

## Bernoulli equation

$$y'+p(x)\,y=q(x)\,y^n,\qquad n\neq0,\ 1.$$
Divide by $y^n$ and substitute $z=y^{1-n}$, $z'=(1-n)\,y^{-n}y'$ — the result is a linear equation
$$z'+(1-n)\,p(x)\,z=(1-n)\,q(x).$$
For $n>0$ the solution $y=0$ is lost in the division — list it separately.

## Riccati equation

$$y'=a(x)\,y^2+b(x)\,y+c(x).$$
In general it cannot be solved by quadratures. If one particular solution $y_1$ is known, the substitution $y=y_1+z$ gives a Bernoulli equation with $n=2$:
$$z'=\bigl(2a\,y_1+b\bigr)\,z+a\,z^2,$$
and then $w=\dfrac1z$ gives a linear equation. A particular solution is guessed from the form of the coefficients: $y_1=\dfrac ax$, $y_1=ax+b$, $y_1=ae^{x}$, and so on. The solution $y_1$ itself ($z=0$) is listed separately if the general formula does not contain it.

## Conditions given by limits or boundedness

If the condition is given not at a point but by a limit or by boundedness of the solution:
1. Find the general solution.
2. Find the $C$ for which the condition holds: usually every solution but one is unbounded because of a term like $C\,e^{x^2}$ or $C\,x^{-a}$.
3. For a linear equation $y'=p(x)\,y+q(x)$ with $P(x)=\displaystyle\int_{x_0}^{x}p(t)\,dt\to+\infty$ the general solution is $y=e^{P(x)}\Bigl(C+\displaystyle\int_{x_0}^{x}q(t)\,e^{-P(t)}\,dt\Bigr)$; only the solution with $C=-\displaystyle\int_{x_0}^{+\infty}q(t)\,e^{-P(t)}\,dt$ does not run off to infinity:
$$y=-e^{P(x)}\int_x^{+\infty}q(t)\,e^{-P(t)}\,dt.$$
4. Limits of the form "an integral divided by a power" are conveniently found by L'Hôpital's rule.

## Integral equations

An equation in which the unknown function stands under an integral with a variable upper limit reduces to a differential equation:
1. Differentiate with respect to $x$, using $\dfrac{d}{dx}\displaystyle\int_0^x g(t)\,dt=g(x)$ and $\dfrac{d}{dx}\displaystyle\int_0^x(x-t)\,y(t)\,dt=\int_0^x y(t)\,dt$.
2. Get the initial conditions by setting $x=0$ in the original and in the differentiated equations: an integral from $0$ to $0$ is zero.
3. Solve the Cauchy problem and check the answer by substituting it into the original equation.

## Exact equations

An equation $M(x,y)\,dx+N(x,y)\,dy=0$ is **exact** if its left-hand side is $dU$ for some function $U(x,y)$. Then the general integral is $U(x,y)=C$.

**Criterion** (in a simply connected domain): $\dfrac{\partial M}{\partial y}=\dfrac{\partial N}{\partial x}$.

**How to find $U$:**
1. $U=\displaystyle\int M\,dx+\varphi(y)$ — integrate in $x$, treating $y$ as a constant.
2. From $U'_y=N$ find $\varphi'(y)$, then $\varphi(y)$.
3. The answer is $U(x,y)=C$.

## Integrating factor

A function $\mu(x,y)\neq0$ is an **integrating factor** if $\mu M\,dx+\mu N\,dy=0$ is exact, i.e. $(\mu M)'_y=(\mu N)'_x$.
- $\mu=\mu(x)$ exists if $\dfrac{M'_y-N'_x}{N}$ depends on $x$ only; then $\dfrac{\mu'}{\mu}=\dfrac{M'_y-N'_x}{N}$.
- $\mu=\mu(y)$ exists if $\dfrac{N'_x-M'_y}{M}$ depends on $y$ only; then $\dfrac{\mu'}{\mu}=\dfrac{N'_x-M'_y}{M}$.
- $\mu=x^\alpha y^\beta$: substitute into $(\mu M)'_y=(\mu N)'_x$ and equate the coefficients of equal powers (problem 212).
- **Spotting exact differentials**: group the terms into expressions from the [[#Table of exact differentials|table]] and find a factor that turns the rest into a differential (problems 195–211).

Multiplying by $\mu$ may lose solutions (where $\mu=\infty$, e.g. $x=0$ for $\mu=\dfrac1{x^2}$) or add extra ones (where $\mu=0$) — check such curves by substitution.

## Table of exact differentials

| Expression | Differential |
|---|---|
| $x\,dy+y\,dx$ | $d(xy)$ |
| $\dfrac{x\,dy-y\,dx}{x^2}$ | $d\!\left(\dfrac yx\right)$ |
| $\dfrac{y\,dx-x\,dy}{y^2}$ | $d\!\left(\dfrac xy\right)$ |
| $\dfrac{x\,dy-y\,dx}{x^2+y^2}$ | $d\left(\operatorname{arctg}\dfrac yx\right)$ |
| $\dfrac{x\,dy-y\,dx}{xy}$ | $d\left(\ln\left\lvert\dfrac yx\right\rvert\right)$ |
| $\dfrac{x\,dy+y\,dx}{xy}$ | $d\left(\ln\lvert xy\rvert\right)$ |
| $x\,dx+y\,dy$ | $\dfrac12\,d\left(x^2+y^2\right)$ |
| $\dfrac{x\,dx+y\,dy}{x^2+y^2}$ | $\dfrac12\,d\ln\left(x^2+y^2\right)$ |
| $2xy\,dx+x^2\,dy$ | $d\left(x^2y\right)$ |

## Orthogonal and isogonal trajectories

1. Write the differential equation of the family $\Phi(x,y,C)=0$: differentiate in $x$ and eliminate $C$ — this gives $y'=f(x,y)$.
2. **Orthogonal trajectories**: the slope of a trajectory is $-\dfrac1f$, i.e. solve $y'=-\dfrac{1}{f(x,y)}$.
3. **Isogonal trajectories** (at an angle $\alpha$): if the angle from the tangent of the curve to the tangent of the trajectory is measured counterclockwise, the slope of the trajectory is $\dfrac{f+\operatorname{tg}\alpha}{1-f\operatorname{tg}\alpha}$; if clockwise, it is $\dfrac{f-\operatorname{tg}\alpha}{1+f\operatorname{tg}\alpha}$.
4. Solve the resulting equation.

## The tangent line in geometric problems

The tangent to a curve $y=y(x)$ at a point $(x,y)$: $Y-y=y'(X-x)$.
- It meets the axis $Ox$ at $X=x-\dfrac{y}{y'}$ and the axis $Oy$ at $Y=y-xy'$.
- The distance from the origin to the tangent is $\dfrac{|y-xy'|}{\sqrt{1+y'^2}}$.
- The length of the tangent segment from the point of tangency to the axis $Ox$ is $\left|\dfrac{y}{y'}\right|\sqrt{1+y'^2}$.

Write the condition of the problem in terms of these quantities to get an equation for $y'$.

## How to check an answer

- **Explicit solution** $y=\varphi(x)$: substitute $\varphi$ and $\varphi'$ into the equation — the result must be an identity.
- **General integral** $U(x,y)=C$: differentiate, $U'_x\,dx+U'_y\,dy=0$, and make sure this equation is proportional to the original one: $M\,U'_y-N\,U'_x\equiv0$.
- **Cauchy problem**: also check the initial condition.
- **Lost solutions** are checked one by one by substitution.

All answers in these notes are checked this way with sympy: `python3 scripts/check_solutions.py`.
