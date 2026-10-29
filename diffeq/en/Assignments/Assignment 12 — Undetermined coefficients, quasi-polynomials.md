---
type: idz
id: idz-12
tags: [idz, added-by-claude, ode/linear-constant]
added_by: claude
status: checked-with-sympy
---
# Assignment 12 — Undetermined coefficients, quasi-polynomials

Languages: [[ИДЗ 12 — Неопределённые коэффициенты, квазимногочлены|RU]] · **EN** · [[Tarea 12 — Coeficientes indeterminados, cuasipolinomios|ES]]

> [!info] Solutions by Claude — not from the lectures
> Task 12 of the individual assignments (semester 3, academic year 2026–2027), all 10 variants. Every answer is checked with sympy by substituting the general solution into the equation (`python3 scripts/check_solutions.py`). The task counts only with a check, which follows every answer.

**Task.** Solve the equations by the method of undetermined coefficients.

Theory (in the [course knowledge base](https://github.com/NikiHunter/difur)): Quasi-monomial, Characteristic polynomial, Practice 17 — Undetermined coefficients (the method was not covered in the lectures). Scheme: for $f=e^{\alpha x}\bigl(P_m(x)\cos\beta x+Q_m(x)\sin\beta x\bigr)$ look for a particular solution
$$
y_*=x^se^{\alpha x}\bigl(R_m(x)\cos\beta x+S_m(x)\sin\beta x\bigr),
$$
where $s$ is the multiplicity of $\alpha+i\beta$ as a root of $P(\lambda)$ (resonance when $s>0$), and $R_m$, $S_m$ are polynomials of degree $m$ with unknown coefficients. A useful "shift" trick: $P(D)\bigl(e^{\gamma x}u\bigr)=e^{\gamma x}P(D+\gamma)u$, where $D=\frac{d}{dx}$; it turns an exponential on the right-hand side into a polynomial.

## Variant 1

**Problem.** $y'''-y''+y'-y=x^2+x$.

**Solution.** $P(\lambda)=(\lambda-1)(\lambda^2+1)$; $0$ is not a root: $y_*=Ax^2+Bx+C$. Substitute: $-2A+2Ax+B-Ax^2-Bx-C=x^2+x$: $-A=1$, $2A-B=1$, $-2A+B-C=0$; $A=-1$, $B=-3$, $C=-1$.

**Answer:** $y=C_1e^{x}+C_2\cos x+C_3\sin x-x^2-3x-1$.

**Check.** $y_*'=-2x-3$, $y_*''=-2$, $y_*'''=0$: $0+2-2x-3+x^2+3x+1=x^2+x$. ✓

## Variant 2

**Problem.** $y^{IV}-2y'''+2y''-2y'+y=e^{x}$.

**Solution.** $P(\lambda)=(\lambda-1)^2(\lambda^2+1)$; $\gamma=1$ is a root of multiplicity 2: $y_*=Ax^2e^{x}$. The shift: $P(D)(e^xu)=e^xP(D+1)u=e^xD^2\bigl((D+1)^2+1\bigr)u$; for $u=Ax^2$: $D^2u=2A$, $(D^2+2D+2)(2A)=4A=1$, $A=\dfrac14$.

**Answer:** $y=(C_1+C_2x)e^{x}+C_3\cos x+C_4\sin x+\dfrac{x^2e^{x}}{4}$.

**Check.** $P(D)\Bigl(\dfrac{x^2e^x}{4}\Bigr)=e^x(D^2+2D+2)D^2\dfrac{x^2}{4}=e^x(D^2+2D+2)\dfrac12=e^x$. ✓

## Variant 3

**Problem.** $y''-2y'+y=x^3$.

**Solution.** $(\lambda-1)^2$; $0$ is not a root: $y_*=Ax^3+Bx^2+Cx+D$. Comparing the coefficients of $x^3,x^2,x,1$: $A=1$; $-6A+B=0$; $6A-4B+C=0$; $2B-2C+D=0$. Hence $B=6$, $C=18$, $D=24$.

**Answer:** $y=(C_1+C_2x)e^{x}+x^3+6x^2+18x+24$.

**Check.** $y_*'=3x^2+12x+18$, $y_*''=6x+12$: $6x+12-6x^2-24x-36+x^3+6x^2+18x+24=x^3$. ✓

## Variant 4

**Problem.** $y^{IV}+y''=x^2+x$.

**Solution.** $\lambda^2(\lambda^2+1)$; $0$ is a root of multiplicity 2: $y_*=x^2(Ax^2+Bx+C)$. It is easier to set $z=y''$: $z''+z=x^2+x$, $z=x^2+x-2$; integrating twice, $y_*=\dfrac{x^4}{12}+\dfrac{x^3}{6}-x^2$.

**Answer:** $y=C_1+C_2x+C_3\cos x+C_4\sin x+\dfrac{x^4}{12}+\dfrac{x^3}{6}-x^2$.

**Check.** $y_*''=x^2+x-2$, $y_*^{IV}=2$: $2+x^2+x-2=x^2+x$. ✓

## Variant 5

**Problem.** $y''+y=x^2\sin x$.

**Solution.** $\lambda=\pm i$; $\gamma=i$ is a simple root (resonance): $y_*=x\bigl((Ax^2+Bx+C)\cos x+(Dx^2+Ex+F)\sin x\bigr)$. In complex form: $z''+z=x^2e^{ix}$, $y_*=\operatorname{Im}z$; $z=e^{ix}u$: $u''+2iu'=x^2$, $u=ax^3+bx^2+cx$: $6ia=1$, $6a+4ib=0$, $2b+2ic=0$, i.e. $a=-\dfrac i6$, $b=\dfrac14$, $c=\dfrac i4$. $\operatorname{Im}\bigl(e^{ix}u\bigr)=\Bigl(\dfrac x4-\dfrac{x^3}{6}\Bigr)\cos x+\dfrac{x^2}{4}\sin x$.

**Answer:** $y=C_1\cos x+C_2\sin x+\Bigl(\dfrac x4-\dfrac{x^3}{6}\Bigr)\cos x+\dfrac{x^2}{4}\sin x$.

**Check.** For $y=a\cos x+b\sin x$: $y''+y=(a''+2b')\cos x+(b''-2a')\sin x$. Here $a=\dfrac x4-\dfrac{x^3}6$, $b=\dfrac{x^2}4$: $a''+2b'=-x+x=0$, $b''-2a'=\dfrac12-\dfrac12+x^2=x^2$. ✓

## Variant 6

**Problem.** $y''+2y'+y=x^2e^{-x}\cos x$.

**Solution.** $(\lambda+1)^2$; $-1\pm i$ are not roots: $y_*=e^{-x}\bigl((Ax^2+Bx+C)\cos x+(Dx^2+Ex+F)\sin x\bigr)$. The shift $y=e^{-x}u$ gives $u''=x^2\cos x$; integrating twice, $u=(6-x^2)\cos x+4x\sin x$ (i.e. $A=-1$, $C=6$, $E=4$, the others are zero).

**Answer:** $y=e^{-x}\bigl(C_1+C_2x+(6-x^2)\cos x+4x\sin x\bigr)$.

**Check.** $u'=2x\cos x+(x^2-2)\sin x$, $u''=2\cos x-2x\sin x+2x\sin x+(x^2-2)\cos x=x^2\cos x$; and $y''+2y'+y=e^{-x}u''$. ✓

## Variant 7

**Problem.** $y'''-y=\sin x$.

**Solution.** $\lambda^3=1$: $\lambda=1$, $-\dfrac12\pm\dfrac{\sqrt3}{2}i$; $\pm i$ are not roots: $y_*=A\cos x+B\sin x$, $y_*'''=A\sin x-B\cos x$. $(A-B)\sin x-(A+B)\cos x=\sin x$: $A=\dfrac12$, $B=-\dfrac12$.

**Answer:** $y=C_1e^{x}+e^{-x/2}\Bigl(C_2\cos\dfrac{\sqrt3x}{2}+C_3\sin\dfrac{\sqrt3x}{2}\Bigr)+\dfrac{\cos x-\sin x}{2}$.

**Check.** $y_*'''=\dfrac{\sin x+\cos x}{2}$, $y_*'''-y_*=\dfrac{\sin x+\cos x-\cos x+\sin x}{2}=\sin x$. ✓

## Variant 8

**Problem.** $y^{IV}-2y''+y=\cos x$.

**Solution.** $(\lambda^2-1)^2$: $\lambda=\pm1$ of multiplicity 2; $\pm i$ are not roots. The equation has only even derivatives, so $y_*=A\cos x$: $(1+2+1)A=1$, $A=\dfrac14$.

**Answer:** $y=(C_1+C_2x)e^{x}+(C_3+C_4x)e^{-x}+\dfrac{\cos x}{4}$.

**Check.** $y_*^{IV}=\dfrac{\cos x}4$, $y_*''=-\dfrac{\cos x}4$: $\dfrac{\cos x}{4}+\dfrac{\cos x}{2}+\dfrac{\cos x}{4}=\cos x$. ✓

## Variant 9

**Problem.** $y'''-3y''+3y'-y=e^{x}\cos2x$.

**Solution.** $(\lambda-1)^3$; $1\pm2i$ are not roots: $y_*=e^{x}(A\cos2x+B\sin2x)$. The shift $y=e^xu$: $u'''=\cos2x$, $u=-\dfrac{\sin2x}{8}$.

**Answer:** $y=e^{x}\Bigl(C_1+C_2x+C_3x^2-\dfrac{\sin2x}{8}\Bigr)$.

**Check.** $u'=-\dfrac{\cos2x}4$, $u''=\dfrac{\sin2x}2$, $u'''=\cos2x$; $y'''-3y''+3y'-y=(D-1)^3(e^xu)=e^xu'''$. ✓

## Variant 10

**Problem.** $y''-4y'+5y=e^{2x}(\sin x+2\cos x)$.

**Solution.** $\lambda=2\pm i$; $\gamma=2+i$ is a simple root (resonance): $y_*=xe^{2x}(A\cos x+B\sin x)$. The shift $y=e^{2x}u$: $P(D+2)=D^2+1$, $u''+u=\sin x+2\cos x$. For $u=x(a\cos x+b\sin x)$: $u''+u=2b\cos x-2a\sin x$, so $b=1$, $a=-\dfrac12$.

**Answer:** $y=e^{2x}\Bigl(C_1\cos x+C_2\sin x+x\sin x-\dfrac{x\cos x}{2}\Bigr)$.

**Check.** $u=x\bigl(-\tfrac12\cos x+\sin x\bigr)$: $u''=\sin x+2\cos x-u$ (by the formula above), i.e. $u''+u=\sin x+2\cos x$, and $y''-4y'+5y=e^{2x}(u''+u)$. ✓
