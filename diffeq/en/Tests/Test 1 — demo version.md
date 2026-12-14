---
type: test
id: kr1-demo
tags: [test, added-by-claude, ode/first-order]
added_by: claude
status: checked-with-sympy
---
# Test 1 — demo version

Languages: [[КР1 — демоверсия|RU]] · **EN** · [[Prueba 1 — versión de demostración|ES]]

> [!info] Solutions by Claude — not from the lectures
> The demo version of test 1 "First-order differential equations": 5 tasks, 4 points each. Every answer is checked with sympy by substituting it into the equation (`python3 scripts/check_solutions.py`). The figures are drawn by [`scripts/build_figures.py`](https://github.com/NikiHunter/difur/blob/tasks/scripts/build_figures.py): grey strokes are the direction field, coloured lines are the isoclines $f(x,y)=k$ (blue $k<0$, grey $k=0$, red $k>0$), black lines are the integral curves found, and a dashed line is an isocline or a line that is itself an integral curve.

Each task is worth up to 4 points. 0 for an incorrect or missing solution, 1 for the idea alone, 2 for partial progress, 3 for minor mistakes or a missing check, and 4 for a correct, verified solution. Source is the RUDN assessment rubric, semester 3, 2026–2027, p. 12.

See also: [[Test 1 — variant 3]], [[Test 1 — preparing for the retake]].

## Task 1

**Problem.** Solve the separable equation $x\,dy-\sqrt{y^2+9}\,dx=0$.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Separable equation, Separation of variables.

**Solution.**
1. Divide by $x\sqrt{y^2+9}$ (for $x\neq0$; the root $\sqrt{y^2+9}\ge3$ never vanishes): $\dfrac{dy}{\sqrt{y^2+9}}=\dfrac{dx}{x}$.
2. Integrate (the "long logarithm"): $\ln\bigl(y+\sqrt{y^2+9}\bigr)=\ln|x|+c$. No absolute value is needed on the left: $y+\sqrt{y^2+9}>0$ for all $y$.
3. Exponentiate: $y+\sqrt{y^2+9}=Cx$, where $C\neq0$ and $Cx>0$ (the sign of $C$ absorbs the absolute value $|x|$).
4. Solve for $y$: $\sqrt{y^2+9}=Cx-y\ \Rightarrow\ y^2+9=C^2x^2-2Cxy+y^2\ \Rightarrow\ y=\dfrac{Cx}{2}-\dfrac{9}{2Cx}$.
5. Lost solutions. We divided by $x$: the line $x=0$ satisfies the equation in symmetric form ($dx=0$, $x\,dy=0$), so it is an integral curve. We divided by $\sqrt{y^2+9}\neq0$, which loses nothing.

**Answer:** $y+\sqrt{y^2+9}=Cx$, i.e. $y=\dfrac{Cx}{2}-\dfrac{9}{2Cx}$ ($C\neq0$, $Cx>0$); and also $x=0$.

**Check.** $y'=\dfrac C2+\dfrac{9}{2Cx^2}$, hence $xy'=\dfrac{Cx}{2}+\dfrac{9}{2Cx}$. On the other hand, $y^2+9=\Bigl(\dfrac{Cx}{2}-\dfrac{9}{2Cx}\Bigr)^2+9=\Bigl(\dfrac{Cx}{2}+\dfrac{9}{2Cx}\Bigr)^2$, and for $Cx>0$ we get $\sqrt{y^2+9}=\dfrac{Cx}{2}+\dfrac{9}{2Cx}=xy'$. ✓

> [!warning] What to watch for
> - Know the integral $\displaystyle\int\frac{dy}{\sqrt{y^2+a^2}}=\ln\bigl|y+\sqrt{y^2+a^2}\bigr|+C$ by heart.
> - Do not forget $x=0$: in the symmetric form $x\,dy-\sqrt{y^2+9}\,dx=0$ this line is a solution.
> - Squaring brings in the condition $Cx-y\ge0$, i.e. $Cx>0$. Without it the formula $y=\frac{Cx}{2}-\frac{9}{2Cx}$ also describes branches of the equation $x\,dy+\sqrt{y^2+9}\,dx=0$ (with the other sign).

![[isoclines-kr1-demo-1.png]]

The isoclines $\dfrac{\sqrt{y^2+9}}{x}=k$ are branches of the hyperbolas $k^2x^2-y^2=9$ (for $kx>0$); the dashed line is the integral line $x=0$.

## Task 2

**Problem.** Solve the homogeneous equation $xy'=y-xe^{y/x}$.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Practice 03 — Homogeneous equations (this topic is not in the lectures).

**Solution.**
1. $y'=\dfrac yx-e^{y/x}$: the right-hand side depends only on $\dfrac yx$, so the equation is homogeneous. Substitute $y=ux$, $y'=u+xu'$.
2. $u+xu'=u-e^{u}\ \Rightarrow\ xu'=-e^{u}\ \Rightarrow\ e^{-u}\,du=-\dfrac{dx}{x}$.
3. Integrate: $-e^{-u}=-\ln|x|-C$, i.e. $e^{-u}=\ln|x|+C$.
4. $u=-\ln\bigl(C+\ln|x|\bigr)$, $y=ux=-x\ln\bigl(C+\ln|x|\bigr)$.
5. Nothing is lost: we divided by $e^{u}\neq0$; for $x=0$ the right-hand side is undefined.

**Answer:** $e^{-y/x}=\ln|x|+C$, i.e. $y=-x\ln\bigl(C+\ln|x|\bigr)$ (where $C+\ln|x|>0$).

**Check.** $y'=-\ln\bigl(C+\ln|x|\bigr)-x\cdot\dfrac{1/x}{C+\ln|x|}=-\ln\bigl(C+\ln|x|\bigr)-\dfrac{1}{C+\ln|x|}$. Since $e^{y/x}=\dfrac{1}{C+\ln|x|}$, we get $xy'=y-xe^{y/x}$. ✓

> [!warning] What to watch for
> - After the substitution $y=ux$ the terms $u$ on the left and on the right cancel; if they do not, there is a mistake in $y'=u+xu'$.
> - $(\ln|x|)'=\dfrac1x$ also holds for $x<0$, so the answer has $\ln|x|$, not $\ln x$.
> - The answer may stay implicit, $e^{-y/x}=\ln|x|+C$: that is the general integral.

![[isoclines-kr1-demo-2.png]]

The isoclines $u-e^{u}=k$ ($u=y/x$) are pairs of rays $y=ux$. Since $u-e^{u}\le-1$, the field decreases everywhere, and the isocline $k=-1$ is the axis $y=0$ (which is not a solution itself).

## Task 3

**Problem.** Solve the equation $y'-y\operatorname{tg}x=y^4\cos x$.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): First-order linear equation, Solving a first-order linear equation, Practice 05 — Bernoulli equations.

**Solution.**
1. This is not a linear equation but a **Bernoulli equation** $y'+p(x)y=q(x)y^n$ with $n=4$; a substitution reduces it to a linear one. Note the solution $y=0$ right away.
2. For $y\neq0$ divide by $y^4$: $y^{-4}y'-y^{-3}\operatorname{tg}x=\cos x$. Substitute $z=y^{-3}$, $z'=-3y^{-4}y'$: $-\dfrac{z'}{3}-z\operatorname{tg}x=\cos x$, i.e. $z'+3z\operatorname{tg}x=-3\cos x$.
3. The homogeneous equation: $\dfrac{dz}{z}=-3\operatorname{tg}x\,dx$, $\ln|z|=3\ln|\cos x|+c$, $z=C\cos^3x$.
4. Variation of the constant: $z=C(x)\cos^3x$, $C'\cos^3x=-3\cos x$, $C'=-\dfrac{3}{\cos^2x}$, $C=-3\operatorname{tg}x+C_1$.
5. $z=\cos^3x\,(C_1-3\operatorname{tg}x)$, and $y^{-3}=z$.

**Answer:** $\dfrac{1}{y^3}=\cos^3x\,(C-3\operatorname{tg}x)$, i.e. $y=\dfrac{1}{\cos x\,\sqrt[3]{C-3\operatorname{tg}x}}$; and also $y=0$.

**Check.** Let $w=C-3\operatorname{tg}x$, $y=\dfrac{w^{-1/3}}{\cos x}$. Then $y'=\dfrac{\sin x}{\cos^2x}\,w^{-1/3}+\dfrac{1}{\cos x}\Bigl(-\dfrac13\Bigr)w^{-4/3}\Bigl(-\dfrac{3}{\cos^2x}\Bigr)=y\operatorname{tg}x+\dfrac{w^{-4/3}}{\cos^3x}$, and $y^4\cos x=\dfrac{w^{-4/3}}{\cos^4x}\cos x=\dfrac{w^{-4/3}}{\cos^3x}$. ✓ For $y=0$: $0=0$. ✓

> [!warning] What to watch for
> - Recognize a Bernoulli equation by the factor $y^n$ on the right; substitute $z=y^{1-n}$.
> - The solution $y=0$ is lost when dividing by $y^4$; add it to the answer.
> - $\int\operatorname{tg}x\,dx=-\ln|\cos x|+C$; the sign here is a frequent arithmetic slip.

![[isoclines-kr1-demo-3.png]]

The isocline $k=0$ consists of the axis $y=0$ (dashed: it is an integral curve too) and the curve $y^3=-\dfrac{\sin x}{\cos^2x}$.

## Task 4

**Problem.** Solve the exact equation $\left(1+y^2\sin 2x\right)dx-2y\cos^2x\,dy=0$.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Exact equation, Criterion for an exact equation, Solving an exact equation.

**Solution.**
1. $M=1+y^2\sin2x$, $N=-2y\cos^2x$. The criterion: $M'_y=2y\sin2x$, $N'_x=-2y\cdot2\cos x\cdot(-\sin x)=2y\sin2x$ are equal.
2. Look for $u$ with $u'_x=M$, $u'_y=N$. It is easier to integrate $N$ in $y$: $u=-y^2\cos^2x+\varphi(x)$.
3. $u'_x=y^2\cdot2\cos x\sin x+\varphi'(x)=y^2\sin2x+\varphi'(x)$; set it equal to $M$: $\varphi'(x)=1$, $\varphi=x$.
4. $u=x-y^2\cos^2x$.

**Answer:** $x-y^2\cos^2x=C$.

**Check.** $u'_x=1+y^2\sin2x=M$, $u'_y=-2y\cos^2x=N$. ✓

> [!warning] What to watch for
> - $(\cos^2x)'=-\sin2x$: this sign decides whether the criterion holds.
> - Do not forget the "constant" $\varphi(x)$ and find it from the second condition.
> - The answer is $u(x,y)=C$, not $u(x,y)$.

![[isoclines-kr1-demo-4.png]]

The integral curves are the level curves $x-y^2\cos^2x=C$; on the axis $y=0$ the field is vertical.

## Task 5

**Problem.** Solve the Lagrange equation $y=xy'^2+y'^2$.

**Solution.**
1. $y'=p$: $y=(x+1)p^2$ is a Lagrange equation $y=x\varphi(p)+\psi(p)$ with $\varphi(p)=\psi(p)=p^2$.
2. Differentiate with respect to $x$, remembering that $dy=p\,dx$: $p=p^2+2(x+1)p\,\dfrac{dp}{dx}$, i.e. $p(1-p)=2(x+1)p\,\dfrac{dp}{dx}$.
3. The roots of $p-\varphi(p)=p-p^2=0$ give the solutions $p=\mathrm{const}$: $p=0\Rightarrow y=0$; $p=1\Rightarrow y=x+1$. Both are checked by substitution.
4. For $p\neq0,1$: $\dfrac{dx}{x+1}=\dfrac{2\,dp}{1-p}$, $\ln|x+1|=-2\ln|1-p|+c$, i.e. $(x+1)(1-p)^2=C$.
5. Eliminate $p$. For $x>-1$, $C=c^2$: $1-p=\pm\dfrac{c}{\sqrt{x+1}}$, $y=(x+1)p^2=\bigl(\sqrt{x+1}\mp c\bigr)^2$; combining the signs, $y=\bigl(\sqrt{x+1}+C\bigr)^2$. For $C=0$ this is $y=x+1$. For $x<-1$ we similarly get $y=-\bigl(\sqrt{-x-1}+C\bigr)^2$.
6. $y=0$ is a singular solution: it is not contained in the general formula, and at every point $(x_0,0)$ it is touched by the curve of the family with $C=-\sqrt{x_0+1}$ (which has $y=y'=0$ at that point).

**Answer:** $y=\bigl(\sqrt{x+1}+C\bigr)^2$ for $x>-1$ and $y=-\bigl(\sqrt{-x-1}+C\bigr)^2$ for $x<-1$; the singular solution $y=0$. In parametric form: $x=\dfrac{C}{(1-p)^2}-1$, $y=(x+1)p^2$.

**Check.** $y=\bigl(\sqrt{x+1}+C\bigr)^2$: $y'=\dfrac{\sqrt{x+1}+C}{\sqrt{x+1}}$, $(x+1)y'^2=\bigl(\sqrt{x+1}+C\bigr)^2=y$. ✓ $y=0$: $0=0$. ✓

> [!warning] What to watch for
> - Differentiate the whole equation $y=x\varphi(p)+\psi(p)$, replacing $y'$ by $p$ and remembering that $p$ is a function of $x$.
> - The solutions $p=\mathrm{const}$ from $p=\varphi(p)$ are lost when dividing by $p-\varphi(p)$; find and check them.
> - In general the equation for $x(p)$ is linear; here it is also separable. If $p$ cannot be eliminated, a parametric answer counts too.
