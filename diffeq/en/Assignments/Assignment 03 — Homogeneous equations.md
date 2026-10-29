---
type: idz
id: idz-03
tags: [idz, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Assignment 03 — Homogeneous equations

Languages: [[ИДЗ 03 — Однородные уравнения|RU]] · **EN** · [[Tarea 03 — Ecuaciones homogéneas|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 3 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every answer is checked with sympy (`python3 scripts/check_solutions.py`). The task counts only with a check, which follows every answer.

**Task.** Solve the equations.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Practice 03 — Homogeneous equations (this topic is not in the lectures). Scheme: $y'=f\bigl(\tfrac yx\bigr)$, substitute $y=ux$, $y'=u+xu'$, then separate the variables in $xu'=f(u)-u$; the roots of $f(u)=u$ give the solutions $y=u_0x$. If there are free terms, first move the origin to the intersection point of the lines.

## Variant 1

**Problem.** $xy'=y+x\cos^2\dfrac xy$.

> [!warning] A probable typo in the problem
> With $\cos^2\dfrac xy$ the equation is homogeneous, but after separating the variables we are left with the integral $\displaystyle\int\frac{du}{\cos^2(1/u)}$, which is not elementary. The standard problem has $\cos^2\dfrac yx$. Both versions are solved below; check the problem against the original.

**Solution (as stated).**
1. $y'=\dfrac yx+\cos^2\dfrac xy$; $y=ux$: $u+xu'=u+\cos^2\dfrac1u$, i.e. $xu'=\cos^2\dfrac1u$.
2. Zeros of the right-hand side: $\cos\dfrac1u=0$, $\dfrac1u=\dfrac\pi2+\pi n$ give the solutions $y=\dfrac{x}{\pi/2+\pi n}$, $n\in\mathbb Z$.
3. Otherwise $\dfrac{du}{\cos^2(1/u)}=\dfrac{dx}{x}$, an answer in quadratures.

**Answer:** $\displaystyle\int^{y/x}\frac{du}{\cos^2(1/u)}=\ln|x|+C$; $y=\dfrac{x}{\pi/2+\pi n}$, $n\in\mathbb Z$.

**Check.** The lines: $y'=\dfrac yx$, $xy'=y$, and $\cos^2\dfrac xy=\cos^2\bigl(\tfrac\pi2+\pi n\bigr)=0$. ✓ The quadrature: if $F'(u)=\dfrac{1}{\cos^2(1/u)}$ and $F\bigl(\tfrac yx\bigr)-\ln|x|=C$, then $F'\cdot\dfrac{xy'-y}{x^2}=\dfrac1x$, i.e. $xy'-y=x\cos^2\dfrac xy$. ✓

**Solution (for $xy'=y+x\cos^2\dfrac yx$).** $xu'=\cos^2u$; $\cos u=0$ gives $y=\bigl(\tfrac\pi2+\pi n\bigr)x$; otherwise $\dfrac{du}{\cos^2u}=\dfrac{dx}{x}$, $\operatorname{tg}u=\ln|x|+C$.

**Answer:** $\operatorname{tg}\dfrac yx=\ln|x|+C$, i.e. $y=x\operatorname{arctg}\bigl(\ln|x|+C\bigr)$; $y=\bigl(\tfrac\pi2+\pi n\bigr)x$.

**Check.** $y'=\operatorname{arctg}L+\dfrac{1}{1+L^2}$, where $L=\ln|x|+C$; $\cos^2\dfrac yx=\cos^2(\operatorname{arctg}L)=\dfrac1{1+L^2}$, hence $xy'=y+x\cos^2\dfrac yx$. ✓

## Variant 2

**Problem.** $(x-y)\,dx+x\,dy=0$.

**Solution.** $y'=\dfrac{y-x}{x}=u-1$; $u+xu'=u-1$, $xu'=-1$, $u=C-\ln|x|$. The line $x=0$ is a solution of the symmetric form ($dx=0$, $x\,dy=0$).

**Answer:** $y=x\bigl(C-\ln|x|\bigr)$; $x=0$.

**Check.** $y'=C-\ln|x|-1$; $(x-y)+xy'=x-Cx+x\ln|x|+Cx-x\ln|x|-x=0$. ✓

## Variant 3

**Problem.** $xy'=y(\ln y-\ln x)$.

**Solution.** $y'=\dfrac yx\ln\dfrac yx=u\ln u$ ($u>0$); $xu'=u(\ln u-1)$. For $\ln u\neq1$: $\dfrac{du}{u(\ln u-1)}=\dfrac{dx}{x}$, $\ln|\ln u-1|=\ln|x|+c$, $\ln u=1+Cx$. The solution $u=e$ ($y=ex$) is included for $C=0$.

**Answer:** $y=xe^{1+Cx}$.

**Check.** $y'=e^{1+Cx}(1+Cx)$, $xy'=y(1+Cx)$; $\ln y-\ln x=\ln\dfrac yx=1+Cx$. ✓

## Variant 4

**Problem.** $x^2\,dy=(y^2-xy+x^2)\,dx$.

**Solution.** $y'=u^2-u+1$; $xu'=u^2-2u+1=(u-1)^2$. $u=1$ ($y=x$) is a solution. Otherwise $\dfrac{du}{(u-1)^2}=\dfrac{dx}{x}$, $-\dfrac{1}{u-1}=\ln|x|+C$, $u=1-\dfrac{1}{\ln|x|+C}$.

**Answer:** $y=x-\dfrac{x}{\ln|x|+C}$; $y=x$.

**Check.** Let $L=\ln|x|+C$: $y'=1-\dfrac1L+\dfrac1{L^2}$; for $u=1-\dfrac1L$: $u^2-u+1=1-\dfrac1L+\dfrac1{L^2}$. ✓ $y=x$: $x^2=x^2-x^2+x^2$. ✓

## Variant 5

**Problem.** $xy'=y+\sqrt{y^2-x^2}$.

**Solution.**
1. For $x>0$: $y=ux$, $xu'=\sqrt{u^2-1}$. $u=\pm1$ ($y=\pm x$) are solutions.
2. Otherwise $\dfrac{du}{\sqrt{u^2-1}}=\dfrac{dx}{x}$, $\ln\bigl|u+\sqrt{u^2-1}\bigr|=\ln|x|+c$, $u+\sqrt{u^2-1}=Cx$, i.e. $y+\sqrt{y^2-x^2}=Cx^2$.
3. Since $\bigl(y+\sqrt{y^2-x^2}\bigr)\bigl(y-\sqrt{y^2-x^2}\bigr)=x^2$, this is the same as $y-\sqrt{y^2-x^2}=\dfrac1C$. Written this way, the integral also works for $x<0$ (see the check).
4. Explicitly: $y^2-x^2=(y-C)^2$, $y=\dfrac{x^2+C^2}{2C}$ under the condition $y\ge C$. The lines $y=\pm x$ are envelopes of these parabolas (singular solutions).

**Answer:** $y-\sqrt{y^2-x^2}=C$, i.e. $y=\dfrac{x^2+C^2}{2C}$ (where $y\ge C$); singular solutions $y=\pm x$.

**Check.** From $y-\sqrt{y^2-x^2}=C$: $y'-\dfrac{yy'-x}{\sqrt{y^2-x^2}}=0$, whence $y'=\dfrac{x}{y-\sqrt{y^2-x^2}}=\dfrac xC$, and $y+\sqrt{y^2-x^2}=\dfrac{x^2}{y-\sqrt{y^2-x^2}}=\dfrac{x^2}{C}=xy'$. ✓ $y=\pm x$: $xy'=\pm x=y+0$. ✓

## Variant 6

**Problem.** $2x^2y'=x^2+y^2$.

**Solution.** $y'=\dfrac{1+u^2}{2}$; $xu'=\dfrac{(u-1)^2}{2}$. $u=1$ ($y=x$) is a solution. Otherwise $\dfrac{2\,du}{(u-1)^2}=\dfrac{dx}{x}$, $-\dfrac{2}{u-1}=\ln|x|+C$, $u=1-\dfrac{2}{\ln|x|+C}$.

**Answer:** $y=x-\dfrac{2x}{\ln|x|+C}$; $y=x$.

**Check.** $L=\ln|x|+C$: $y'=1-\dfrac2L+\dfrac2{L^2}$; for $u=1-\dfrac2L$: $\dfrac{1+u^2}{2}=\dfrac{2-\frac4L+\frac4{L^2}}{2}=1-\dfrac2L+\dfrac2{L^2}$. ✓

## Variant 7

**Problem.** $(4x-3y)\,dx+(2y-3x)\,dy=0$.

**Solution.** $y'=\dfrac{3u-4}{2u-3}$; $xu'=\dfrac{3u-4}{2u-3}-u=-\dfrac{2(u-1)(u-2)}{2u-3}$. Since $\dfrac{2u-3}{(u-1)(u-2)}=\dfrac1{u-1}+\dfrac1{u-2}$: $\ln|(u-1)(u-2)|=-2\ln|x|+c$, $(u-1)(u-2)x^2=C$, i.e. $(y-x)(y-2x)=C$. The lines $y=x$, $y=2x$ ($u=1,2$) are included for $C=0$. (The equation is also exact: $M'_y=N'_x=-3$.)

**Answer:** $y^2-3xy+2x^2=C$.

**Check.** $d(2x^2-3xy+y^2)=(4x-3y)\,dx+(2y-3x)\,dy$. ✓

## Variant 8

**Problem.** $(y-x)\,dx+(y+x)\,dy=0$.

**Solution.** $y'=\dfrac{1-u}{1+u}$; $xu'=\dfrac{1-2u-u^2}{1+u}$; $\dfrac{(1+u)\,du}{1-2u-u^2}=\dfrac{dx}{x}$, $-\dfrac12\ln|1-2u-u^2|=\ln|x|+c$, $x^2(1-2u-u^2)=C$. The lines $y=(-1\pm\sqrt2)x$ (the roots of $1-2u-u^2=0$) are included for $C=0$.

**Answer:** $x^2-2xy-y^2=C$.

**Check.** $d(x^2-2xy-y^2)=(2x-2y)\,dx-(2x+2y)\,dy=-2\bigl[(y-x)\,dx+(y+x)\,dy\bigr]=0$. ✓

## Variant 9

**Problem.** $x+y-2+(1-x)\,y'=0$.

**Solution.** The lines $x+y-2=0$ and $1-x=0$ meet at $(1,1)$. Substitute $x=\xi+1$, $y=\eta+1$: $\xi+\eta-\xi\eta'=0$, $\eta'=1+\dfrac\eta\xi$. $\eta=u\xi$: $\xi u'=1$, $u=\ln|\xi|+C$. The line $x=1$ is a solution of the symmetric form. (The equation is also linear: $y'+\dfrac{y}{1-x}=\dfrac{2-x}{1-x}$.)

**Answer:** $y=1+(x-1)\bigl(\ln|x-1|+C\bigr)$; $x=1$.

**Check.** $y'=\ln|x-1|+C+1$; $(1-x)y'=-(x-1)\bigl(\ln|x-1|+C\bigr)-(x-1)$, $x+y-2=(x-1)+(x-1)\bigl(\ln|x-1|+C\bigr)$; the sum is zero. ✓

## Variant 10

**Problem.** $(x+y-2)\,dx+(x-y+4)\,dy=0$.

**Solution.** The lines $x+y=2$, $x-y=-4$ meet at $(-1,3)$. Substitute $x=\xi-1$, $y=\eta+3$: $(\xi+\eta)\,d\xi+(\xi-\eta)\,d\eta=0$, $\eta'=\dfrac{1+u}{u-1}$. $\xi u'=\dfrac{1+2u-u^2}{u-1}$; $\dfrac{(u-1)\,du}{1+2u-u^2}=\dfrac{d\xi}{\xi}$, $-\dfrac12\ln|1+2u-u^2|=\ln|\xi|+c$, $\xi^2+2\xi\eta-\eta^2=C$. Back to $(x+1)^2+2(x+1)(y-3)-(y-3)^2=C$, which after expanding the brackets (the constant $-14$ goes into $C$) gives the answer. (The equation is also exact: $M'_y=N'_x=1$.)

**Answer:** $x^2+2xy-y^2-4x+8y=C$.

**Check.** $d(x^2+2xy-y^2-4x+8y)=(2x+2y-4)\,dx+(2x-2y+8)\,dy=2\bigl[(x+y-2)\,dx+(x-y+4)\,dy\bigr]=0$. ✓
