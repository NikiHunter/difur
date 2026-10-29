---
type: idz
id: idz-15
tags: [idz, added-by-claude, ode/systems]
added_by: claude
status: checked-with-sympy
---
# Assignment 15 — Inhomogeneous linear systems

Languages: [[ИДЗ 15 — Неоднородные линейные системы|RU]] · **EN** · [[Tarea 15 — Sistemas lineales no homogéneos|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 15 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every answer is checked with sympy by substituting it into both equations and into the initial conditions (`python3 scripts/check_solutions.py`). The task counts only with a check, which follows every answer.

**Task.** Solve the systems of differential equations.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Inhomogeneous linear system, Lagrange's method for linear systems, Theorem on the general solution of an inhomogeneous linear system. Scheme: $X=X_0+X_*$, where $X_0$ is the general solution of the homogeneous system and $X_*$ is a particular solution. A particular solution comes from Lagrange's method ($X=\Phi(t)C(t)$, $\Phi C'=F$), from a guess (when the right-hand side is a quasi-polynomial) or from eliminating an unknown. It is convenient to check $X_*$: the general solution of the homogeneous system is checked as in [[Assignment 14 — Homogeneous linear systems|Assignment 14]].

## Variant 1

**Problem.** $\dfrac{dx}{dt}=y+\operatorname{tg}^2t-1$, $\dfrac{dy}{dt}=-x+\operatorname{tg}t$.

**Solution.** Eliminate $x$: $y''=-x'+\dfrac1{\cos^2t}=-y-\operatorname{tg}^2t+1+\dfrac{1}{\cos^2t}=-y+2$ (since $\frac1{\cos^2t}-\operatorname{tg}^2t=1$). $y''+y=2$: $y=C_1\cos t+C_2\sin t+2$; $x=\operatorname{tg}t-y'$.

**Answer:** $x=\operatorname{tg}t+C_1\sin t-C_2\cos t$, $y=C_1\cos t+C_2\sin t+2$.

**Check.** $x'=\dfrac1{\cos^2t}+C_1\cos t+C_2\sin t$ and $y+\operatorname{tg}^2t-1=C_1\cos t+C_2\sin t+1+\operatorname{tg}^2t$ are equal; $y'=-C_1\sin t+C_2\cos t=-x+\operatorname{tg}t$. ✓

## Variant 2

**Problem.** $\dfrac{dx}{dt}=2y-x$, $\dfrac{dy}{dt}=4y-3x+\dfrac{e^{3t}}{e^{2t}+1}$.

**Solution.** $\lambda^2-3\lambda+2=0$: $\lambda=1$, $v_1=(1,1)$; $\lambda=2$, $v_2=(2,3)$. Lagrange's method: $X=C_1(t)e^{t}v_1+C_2(t)e^{2t}v_2$,
$C_1'e^t+2C_2'e^{2t}=0$, $C_1'e^t+3C_2'e^{2t}=f$, $f=\dfrac{e^{3t}}{e^{2t}+1}$. Hence $C_2'=\dfrac{e^{t}}{e^{2t}+1}$, $C_2=\operatorname{arctg}e^{t}$; $C_1'=-\dfrac{2e^{2t}}{e^{2t}+1}$, $C_1=-\ln(1+e^{2t})$.

**Answer:** $x=C_1e^{t}+2C_2e^{2t}-e^{t}\ln(1+e^{2t})+2e^{2t}\operatorname{arctg}e^{t}$, $y=C_1e^{t}+3C_2e^{2t}-e^{t}\ln(1+e^{2t})+3e^{2t}\operatorname{arctg}e^{t}$.

**Check.** Let $L=\ln(1+e^{2t})$, $\Phi=\operatorname{arctg}e^t$, $L'=\dfrac{2e^{2t}}{1+e^{2t}}$, $\Phi'=\dfrac{e^t}{1+e^{2t}}$. For $x_*=-e^tL+2e^{2t}\Phi$, $y_*=-e^tL+3e^{2t}\Phi$: $x_*'=-e^tL+4e^{2t}\Phi-2f+2f=2y_*-x_*$; $y_*'=-e^tL+6e^{2t}\Phi-2f+3f=4y_*-3x_*+f$. ✓

## Variant 3

**Problem.** $\dfrac{dx}{dt}=-4x-2y+\dfrac{2}{e^t-1}$, $\dfrac{dy}{dt}=6x+3y-\dfrac{3}{e^t-1}$.

**Solution.** $\operatorname{tr}\mathbb A=-1$, $\det\mathbb A=0$: $\lambda=0$, $v_0=(1,-2)$; $\lambda=-1$, $v_1=(2,-3)$. The right-hand side is $F=g(t)\,v_1$, $g=\dfrac1{e^t-1}$. Lagrange: $C_1'v_0+C_2'e^{-t}v_1=gv_1$, i.e. $C_1'=0$, $C_2'=ge^{t}=\dfrac{e^t}{e^t-1}$, $C_2=\ln|e^t-1|$.

**Answer:** $x=C_1+2C_2e^{-t}+2e^{-t}\ln|e^t-1|$, $y=-2C_1-3C_2e^{-t}-3e^{-t}\ln|e^t-1|$.

**Check.** $X_*=e^{-t}\ln|e^t-1|\,v_1$, $\mathbb Av_1=-v_1$: $X_*'=-X_*+e^{-t}\dfrac{e^t}{e^t-1}v_1=\mathbb AX_*+F$. ✓

## Variant 4

**Problem.** $\dfrac{dx}{dt}=x-y+\dfrac1{\cos t}$, $\dfrac{dy}{dt}=2x-y$.

**Solution.** From the second equation $x=\dfrac{y'+y}{2}$; the first: $\dfrac{y''+y'}{2}=\dfrac{y'+y}{2}-y+\dfrac1{\cos t}$, i.e. $y''+y=\dfrac{2}{\cos t}$. Variation of constants: $C_1'=-2\operatorname{tg}t$, $C_1=2\ln|\cos t|$; $C_2'=2$, $C_2=2t$. $y=C_1\cos t+C_2\sin t+2\cos t\ln|\cos t|+2t\sin t$, $x=\dfrac{y'+y}{2}$.

**Answer:** $x=\dfrac{(C_1+C_2)\cos t+(C_2-C_1)\sin t}{2}+(\cos t-\sin t)\ln|\cos t|+t(\cos t+\sin t)$, $y=C_1\cos t+C_2\sin t+2\cos t\ln|\cos t|+2t\sin t$.

**Check.** The second equation holds by the construction of $x$, and the first is equivalent to $y''+y=\dfrac2{\cos t}$. For $y_*=2(\cos t\ln|\cos t|+t\sin t)$: $y_*'=2(-\sin t\ln|\cos t|+t\cos t)$, $y_*''=2\Bigl(-\cos t\ln|\cos t|+\dfrac{\sin^2t}{\cos t}+\cos t-t\sin t\Bigr)$, $y_*''+y_*=\dfrac{2(\sin^2t+\cos^2t)}{\cos t}=\dfrac2{\cos t}$. ✓

## Variant 5

**Problem.** $\dfrac{dx}{dt}=3x-2y$, $\dfrac{dy}{dt}=2x-y+15\sqrt t\,e^{t}$.

**Solution.** From the first equation $y=\dfrac{3x-x'}{2}$; the second gives $x''-2x'+x=-30\sqrt t\,e^{t}$. $x=e^tu$: $u''=-30t^{1/2}$, $u=C_1+2C_2t-8t^{5/2}$. Then $y=e^t\Bigl(u-\dfrac{u'}2\Bigr)$.

**Answer:** $x=e^{t}\bigl(C_1+2C_2t-8t^{5/2}\bigr)$, $y=e^{t}\bigl(C_1+C_2(2t-1)-8t^{5/2}+10t^{3/2}\bigr)$.

**Check.** With $x=e^tu$, $y=e^t(u-\tfrac{u'}2)$: $x'=e^t(u+u')=3x-2y$ for every $u$; $y'=e^t\Bigl(u+\dfrac{u'}2-\dfrac{u''}2\Bigr)$ and $2x-y+15\sqrt te^t=e^t\Bigl(u+\dfrac{u'}2+15\sqrt t\Bigr)$ are equal because $u''=-30\sqrt t$. ✓

## Variant 6

**Problem.** $\dfrac{dx}{dt}+2x-y=-e^{2t}$, $\dfrac{dy}{dt}+3x-2y=6e^{2t}$.

**Solution.** $x'=-2x+y-e^{2t}$, $y'=-3x+2y+6e^{2t}$; $\lambda^2-1=0$: $\lambda=1$, $v=(1,3)$; $\lambda=-1$, $v=(1,1)$. The particular solution $X_*=(a,b)e^{2t}$ ($2$ is not an eigenvalue): $2a=-2a+b-1$, $2b=-3a+2b+6$; $a=2$, $b=9$.

**Answer:** $x=C_1e^{t}+C_2e^{-t}+2e^{2t}$, $y=3C_1e^{t}+C_2e^{-t}+9e^{2t}$.

**Check.** $x_*'+2x_*-y_*=(4+4-9)e^{2t}=-e^{2t}$; $y_*'+3x_*-2y_*=(18+6-18)e^{2t}=6e^{2t}$. ✓

## Variant 7

**Problem.** $\dfrac{dx}{dt}=x+y-\cos t$, $\dfrac{dy}{dt}=-y-2x+\cos t+\sin t$, $x(0)=1$, $y(0)=-2$.

**Solution.** From the first equation $y=x'-x+\cos t$; the second: $x''-x'-\sin t=-x-x'+\sin t$, i.e. $x''+x=2\sin t$ (resonance): $x_*=-t\cos t$. $x=C_1\cos t+C_2\sin t-t\cos t$, $y=(C_2-C_1)\cos t-(C_1+C_2)\sin t+t(\sin t+\cos t)$. The conditions: $C_1=1$, $C_2-C_1=-2$, $C_2=-1$.

**Answer:** $x=\cos t-\sin t-t\cos t$, $y=-2\cos t+t(\sin t+\cos t)$.

**Check.** $x'=-2\cos t-\sin t+t\sin t$ and $x+y-\cos t=-2\cos t-\sin t+t\sin t$; $y'=3\sin t+\cos t+t\cos t-t\sin t$ and $-y-2x+\cos t+\sin t=3\sin t+\cos t-t\sin t+t\cos t$; $x(0)=1$, $y(0)=-2$. ✓

## Variant 8

**Problem.** $\dfrac{dx}{dt}=y$, $\dfrac{dy}{dt}=-x+\dfrac{1}{\cos t}$.

**Solution.** $x''+x=\dfrac{1}{\cos t}$. Variation: $C_1'=-\operatorname{tg}t$, $C_1=\ln|\cos t|$; $C_2'=1$, $C_2=t$. $x=C_1\cos t+C_2\sin t+\cos t\ln|\cos t|+t\sin t$, $y=x'$.

**Answer:** $x=C_1\cos t+C_2\sin t+\cos t\ln|\cos t|+t\sin t$, $y=-C_1\sin t+C_2\cos t-\sin t\ln|\cos t|+t\cos t$.

**Check.** $x_*'=-\sin t\ln|\cos t|-\sin t+\sin t+t\cos t=y_*$; $y_*'=-\cos t\ln|\cos t|+\dfrac{\sin^2t}{\cos t}+\cos t-t\sin t=-x_*+\dfrac{1}{\cos t}$. ✓

## Variant 9

**Problem.** $\dfrac{dx}{dt}=3x+y+\dfrac1t-4\ln t$, $\dfrac{dy}{dt}=-x+y+\dfrac1t$.

**Solution.** $\lambda^2-4\lambda+4=0$, $\lambda=2$ of multiplicity 2; $v=(1,-1)$, $w=(1,0)$. A particular solution by elimination: from the second equation $x=y-y'+\dfrac1t$, and the first gives $y''-4y'+4y=4\ln t-\dfrac4t-\dfrac1{t^2}$, which is satisfied by $y=\ln t$; then $x=\ln t-\dfrac1t+\dfrac1t=\ln t$.

**Answer:** $x=e^{2t}\bigl(C_1+C_2(t+1)\bigr)+\ln t$, $y=-e^{2t}(C_1+C_2t)+\ln t$.

**Check.** $x_*=y_*=\ln t$: $x_*'=\dfrac1t=3\ln t+\ln t+\dfrac1t-4\ln t$; $y_*'=\dfrac1t=-\ln t+\ln t+\dfrac1t$. The homogeneous part: $x'=e^{2t}(2C_1+2C_2t+3C_2)=3x+y$, $y'=-e^{2t}(2C_1+2C_2t+C_2)=-x+y$. ✓

## Variant 10

**Problem.** $\dfrac{dx}{dt}=3x+2y+3e^{2t}$, $\dfrac{dy}{dt}=x+2y+e^{2t}$.

**Solution.** $\lambda^2-5\lambda+4=0$: $\lambda=1$, $v=(1,-1)$; $\lambda=4$, $v=(2,1)$. $X_*=(a,b)e^{2t}$: $2a=3a+2b+3$, $2b=a+2b+1$; $a=-1$, $b=-1$.

**Answer:** $x=C_1e^{t}+2C_2e^{4t}-e^{2t}$, $y=-C_1e^{t}+C_2e^{4t}-e^{2t}$.

**Check.** $x_*'=-2e^{2t}=(-3-2+3)e^{2t}$; $y_*'=-2e^{2t}=(-1-2+1)e^{2t}$. The homogeneous part: $\mathbb A(1,-1)^T=(1,-1)^T$, $\mathbb A(2,1)^T=(8,4)^T=4(2,1)^T$. ✓
