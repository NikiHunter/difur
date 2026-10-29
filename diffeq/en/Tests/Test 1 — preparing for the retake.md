---
type: test-guide
id: kr1-retake
tags: [test, added-by-claude, ode/first-order]
added_by: claude
status: checked-with-sympy
---
# Test 1 — preparing for the retake

Languages: [[КР1 — подготовка к пересдаче|RU]] · **EN** · [[Prueba 1 — preparación para la recuperación|ES]]

> [!info] A guide by Claude — not from the lectures
> What test 1 checks, where points are lost most often, and how not to repeat that at the retake. Worked versions: [[Test 1 — demo version]], [[Test 1 — variant 3]]. The examples below were written for this guide; every answer is checked with sympy (`python3 scripts/check_solutions.py`).

## How the test is built

Five tasks, 4 points each, one per type of first-order equation:

| № | Type | How to recognize it | What to do |
|---:|---|---|---|
| 1 | separable | $y'=f(x)g(y)$ or $M_1(x)M_2(y)\,dx+N_1(x)N_2(y)\,dy=0$ | separate the variables, integrate |
| 2 | homogeneous | $y'=f\bigl(\tfrac yx\bigr)$; in $M\,dx+N\,dy=0$ the functions $M$, $N$ are homogeneous of the same degree | substitute $y=ux$ |
| 3 | linear or Bernoulli | $y'+p(x)y=q(x)$, or $q(x)y^n$ on the right; sometimes linear in $x(y)$ | variation of the constant (Bernoulli: $z=y^{1-n}$) |
| 4 | exact | $M'_y=N'_x$; if not, look for $\mu(x)$ or $\mu(y)$ | find $u$ with $du=M\,dx+N\,dy$ |
| 5 | Lagrange or Clairaut | $y=x\varphi(y')+\psi(y')$; Clairaut when $\varphi(p)=p$ | $y'=p$, differentiate with respect to $x$ |

Grading: 4 — correct; 3 — minor arithmetic mistakes; 2 — some progress, but the solution is incomplete; 0 — wrong. Hence the main point: **a complete solution is worth as much as correct arithmetic**. A solution lost in a division, or a forgotten singular solution, turns a "4" into a "2".

## A checklist for every task

1. **Type.** Name it in the first line of the solution: this shows the grader that the method was chosen deliberately.
2. **Division.** Before each division, write down what you divide by and check whether the zeros of that expression are solutions ($y=0$, $y=\pm1$, $x=0$, $u=u_0$, $p=p_0$…).
3. **Absolute values and domains.** $\int\frac{dx}{x}=\ln|x|$; after exponentiating, the sign goes into the constant. If you squared or took a root, write down the condition under which the formula holds.
4. **The constant.** Watch which values of $C$ are allowed ($C\neq0$, $C>0$); sometimes a lost solution is included in the answer for $C=0$, and then it is worth saying so.
5. **The answer.** A general integral $\Phi(x,y)=C$ is accepted; an explicit $y(x)$ is not required. In a Cauchy problem, find $C$ and choose the right branch (the sign of a root, the interval).
6. **The check.** Substitute the answer into the equation (or differentiate the general integral). It takes two or three lines and catches almost every arithmetic mistake.

## Task 1 — separable equations

Algorithm: bring the equation to the form $\dfrac{dy}{g(y)}=f(x)\,dx$, integrate, then check the zeros of $g(y)$ (and of the factors at $dx$, $dy$ in the symmetric form). Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Separation of variables, Separable equation.

Typical mistakes: the solution $g(y)=0$ is lost; a wrong table integral; in a Cauchy problem the branch of the root is not chosen; the absolute value under the logarithm is forgotten.

### Example 1.1

Solve the equation $y'=2x\sqrt y$.

**Answer:** $y=\Bigl(\dfrac{x^2}{2}+C\Bigr)^2$ for $\dfrac{x^2}{2}+C\ge0$; and also $y=0$.

> [!tip]- Solution
> 1. $y=0$ is a solution. For $y>0$: $\dfrac{dy}{\sqrt y}=2x\,dx$, $2\sqrt y=x^2+2C$, $\sqrt y=\dfrac{x^2}{2}+C$.
> 2. Square, keeping the condition $\dfrac{x^2}{2}+C\ge0$: without it you get "solutions" with $y'=-2x\sqrt y$.
> 3. Through every point of the axis $y=0$ pass both $y=0$ and curves of the family: uniqueness fails ($f'_y=\dfrac{x}{\sqrt y}$ is unbounded as $y\to0$), so $y=0$ must be in the answer.

### Example 1.2

Solve the Cauchy problem $x(1+y^2)\,dx-y(1+x^2)\,dy=0$, $y(0)=1$.

**Answer:** $y=\sqrt{2x^2+1}$.

> [!tip]- Solution
> 1. $\dfrac{x\,dx}{1+x^2}=\dfrac{y\,dy}{1+y^2}$, $\ln(1+x^2)=\ln(1+y^2)-\ln C$, i.e. $1+y^2=C(1+x^2)$.
> 2. $y(0)=1$: $2=C$, $y^2=2x^2+1$.
> 3. The initial condition chooses the branch: $y(0)=1>0$, so $y=+\sqrt{2x^2+1}$. The answer $y^2=2x^2+1$ would be incomplete: it also contains the branch $y=-\sqrt{2x^2+1}$.

## Task 2 — homogeneous equations

Algorithm: make sure that $f(tx,ty)=f(x,y)$; substitute $y=ux$, $y'=u+xu'$; you get the separable equation $xu'=g(u)-u$. The roots of $g(u)=u$ give straight-line solutions $y=u_0x$. If the equation has free terms (like $x+y-2$), first shift $x=\xi+x_0$, $y=\eta+y_0$ to the intersection point of the lines. Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Practice 03 — Homogeneous equations.

Typical mistakes: $y'=u'$ instead of $u+xu'$; the lines $y=u_0x$ are lost; the back substitution $u=y/x$ is not made.

### Example 2.1

Solve the equation $xy'=y+x\operatorname{tg}\dfrac yx$.

**Answer:** $\sin\dfrac yx=Cx$.

> [!tip]- Solution
> 1. $y=ux$: $u+xu'=u+\operatorname{tg}u$, $xu'=\operatorname{tg}u$, $\dfrac{\cos u\,du}{\sin u}=\dfrac{dx}{x}$.
> 2. $\ln|\sin u|=\ln|x|+c$, $\sin u=Cx$.
> 3. The roots of $\operatorname{tg}u=0$, i.e. $u=\pi n$, give the lines $y=\pi nx$; they are included in the answer for $C=0$, which is worth noting.

### Example 2.2

Solve the equation $y'=\dfrac{x+y}{x-y}$.

**Answer:** $\operatorname{arctg}\dfrac yx=\ln\sqrt{x^2+y^2}+C$ (in polar coordinates, the logarithmic spirals $r=Ce^{\varphi}$).

> [!tip]- Solution
> 1. $y=ux$: $u+xu'=\dfrac{1+u}{1-u}$, $xu'=\dfrac{1+u^2}{1-u}$.
> 2. $\dfrac{(1-u)\,du}{1+u^2}=\dfrac{dx}{x}$: $\operatorname{arctg}u-\dfrac12\ln(1+u^2)=\ln|x|+C$.
> 3. $\dfrac12\ln(1+u^2)+\ln|x|=\ln\sqrt{x^2+y^2}$, which gives the answer. Nothing is lost: $1+u^2\neq0$.

## Task 3 — linear and Bernoulli equations

Algorithm: write $y'+p(x)y=q(x)$; solve the homogeneous equation $y=Ce^{-\int p\,dx}$; vary $C=C(x)$ (or look for $y=uv$). Bernoulli $y'+py=qy^n$: divide by $y^n$, $z=y^{1-n}$, plus the solution $y=0$ for $n>0$. If $x$ enters linearly and $y$ does not, solve for $x(y)$. Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Solving a first-order linear equation, Practice 05 — Bernoulli equations.

Typical mistakes: not noticing that the equation is linear in $x(y)$; losing $y=0$ in a Bernoulli equation; in the variation the terms with $C(x)$ do not cancel, which means a mistake in the homogeneous solution.

### Example 3.1

Solve the equation $y'+\dfrac yx=xy^2$.

**Answer:** $y=\dfrac{1}{x(C-x)}$; and also $y=0$.

> [!tip]- Solution
> 1. Bernoulli with $n=2$; $y=0$ is a solution. Otherwise divide by $y^2$ and set $z=\dfrac1y$, $z'=-\dfrac{y'}{y^2}$: $-z'+\dfrac zx=x$, i.e. $z'-\dfrac zx=-x$.
> 2. Homogeneous: $z=Cx$. Variation: $C'x=-x$, $C=-x+C_1$, $z=x(C_1-x)$.
> 3. $y=\dfrac1z$.

### Example 3.2

Solve the equation $(x+y^2)\,y'=y$.

**Answer:** $x=y^2+Cy$; and also $y=0$.

> [!tip]- Solution
> 1. As an equation for $y$ it is nonlinear, but $\dfrac{dx}{dy}=\dfrac{x+y^2}{y}$, i.e. $x'-\dfrac xy=y$, is linear in $x(y)$.
> 2. Homogeneous: $x=Cy$. Variation: $C'y=y$, $C=y+C_1$, $x=y^2+C_1y$.
> 3. Passing to $\dfrac{dx}{dy}$ we divided by $y$: the line $y=0$ is a solution too ($y'=0$, $x\cdot0=0$).

## Task 4 — exact equations

Algorithm: check $M'_y=N'_x$; find $u=\int M\,dx+\varphi(y)$ (or $\int N\,dy+\varphi(x)$), choose $\varphi$ from the second condition; the answer is $u=C$. If the criterion fails: $\dfrac{M'_y-N'_x}{N}=h(x)\Rightarrow\mu=e^{\int h\,dx}$; $\dfrac{N'_x-M'_y}{M}=h(y)\Rightarrow\mu=e^{\int h\,dy}$. Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Criterion for an exact equation, Solving an exact equation, Integrating factor method.

Typical mistakes: the function $\varphi$ is forgotten; the answer is written as $u$ without "$=C$"; solutions where $\mu$ is undefined are lost ($y=0$ for $\mu=1/y^2$).

### Example 4.1

Solve the equation $(2xy+3)\,dx+(x^2-4y)\,dy=0$.

**Answer:** $x^2y+3x-2y^2=C$.

> [!tip]- Solution
> 1. $M'_y=2x=N'_x$: the equation is exact.
> 2. $u=\int(2xy+3)\,dx=x^2y+3x+\varphi(y)$; $u'_y=x^2+\varphi'=x^2-4y$, $\varphi=-2y^2$.

### Example 4.2

Solve the equation $(y+xy^2)\,dx-x\,dy=0$.

**Answer:** $\dfrac xy+\dfrac{x^2}{2}=C$; and also $y=0$.

> [!tip]- Solution
> 1. $M'_y=1+2xy$, $N'_x=-1$: the criterion fails. $\dfrac{N'_x-M'_y}{M}=\dfrac{-2-2xy}{y(1+xy)}=-\dfrac2y$ depends only on $y$: $\mu=e^{-2\ln|y|}=\dfrac1{y^2}$.
> 2. $\Bigl(\dfrac1y+x\Bigr)dx-\dfrac{x}{y^2}\,dy=0$, $u=\dfrac xy+\dfrac{x^2}{2}$.
> 3. $\mu$ is undefined for $y=0$, and $y=0$ is a solution of the original equation ($dy=0$, $M=0$). Without it the answer is incomplete.

## Task 5 — Lagrange and Clairaut equations

Algorithm: $y'=p$, $y=x\varphi(p)+\psi(p)$; differentiate with respect to $x$: $p=\varphi(p)+\bigl(x\varphi'(p)+\psi'(p)\bigr)\dfrac{dp}{dx}$. For $x(p)$ this is a linear equation; the answer is parametric: $x=x(p,C)$, $y=x\varphi(p)+\psi(p)$. Separately, the roots of $p=\varphi(p)$ (lines). Clairaut ($\varphi(p)=p$): the general solution is $y=Cx+\psi(C)$, the singular one comes from $x+\psi'(p)=0$.

Typical mistakes: an error when differentiating with respect to $x$ (the factor $\frac{dp}{dx}$ is forgotten); the singular solution of a Clairaut equation is not found; the lines from $p=\varphi(p)$ are lost.

### Example 5.1

Solve the equation $y=xy'+\dfrac{1}{y'}$.

**Answer:** $y=Cx+\dfrac1C$; the singular solution $y^2=4x$.

> [!tip]- Solution
> 1. Clairaut with $\psi(p)=\dfrac1p$: the general solution is $y=Cx+\dfrac1C$.
> 2. $x+\psi'(p)=x-\dfrac1{p^2}=0$: $p=\pm\dfrac1{\sqrt x}$, $y=xp+\dfrac1p=\pm2\sqrt x$, i.e. $y^2=4x$, the envelope of the lines of the family.

### Example 5.2

Solve the equation $y=2xy'-y'^2$.

**Answer:** $x=\dfrac{C}{p^2}+\dfrac{2p}{3}$, $y=\dfrac{2C}{p}+\dfrac{p^2}{3}$; and also $y=0$.

> [!tip]- Solution
> 1. Lagrange with $\varphi(p)=2p$, $\psi(p)=-p^2$. Differentiate: $p=2p+(2x-2p)\dfrac{dp}{dx}$, i.e. $-p=2(x-p)\dfrac{dp}{dx}$.
> 2. $p=\varphi(p)\iff p=0$: the line $y=0$ is a solution.
> 3. For $p\neq0$: $\dfrac{dx}{dp}=-\dfrac{2x}{p}+2$ is linear in $x$; $x=\dfrac{C}{p^2}+\dfrac{2p}{3}$, and $y=2xp-p^2=\dfrac{2C}{p}+\dfrac{p^2}{3}$.
> 4. $y=0$ is not a singular solution: another curve of the family passes through the point $(x_0,0)$, but with a different slope $p=2x_0$, so there is no tangency (except at the point $x_0=0$).

## Where to practise more

- The individual assignments with solutions: [[Assignment 02 — Separable equations|Assignment 2]], [[Assignment 03 — Homogeneous equations|Assignment 3]], [[Assignment 04 — First-order linear equations|Assignment 4]], [[Assignment 05 — Exact equations|Assignment 5]], [[Assignment 06 — Integrating factor|Assignment 6]], [[Assignment 07 — Lagrange and Clairaut equations|Assignment 7]], 10 problems for each type.
- Filippov's problem book with step-by-step solutions linked to the theory: [[Filippov — contents]] — separable, homogeneous and linear equations, Bernoulli and Riccati equations, exact equations, integrating factors.
- [The practice section of the course knowledge base](https://github.com/NikiHunter/difur): topics 1–7, with answers and folded solutions; the isocline figures are in topic 1.
- A timed run: solve variant 3 without looking, in the time allowed for the test, then compare with [[Test 1 — variant 3]] using the checklist above.
