---
id: idz-12
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/linear-constant
added_by: claude
---
# Tarea 12 — Coeficientes indeterminados, cuasipolinomios

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 12 — Coeficientes indeterminados, cuasipolinomios.md`](<../../../diffeq/es/Tareas/Tarea 12 — Coeficientes indeterminados, cuasipolinomios.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 12 — Неопределённые коэффициенты, квазимногочлены.md>) · [EN](<../../en/Assignments/Assignment 12 — Undetermined coefficients, quasi-polynomials.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 12 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy sustituyendo la solución general en la ecuación (`python3 scripts/check_solutions.py`). La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva las ecuaciones por el método de coeficientes indeterminados.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Cuasimonomio, Polinomio característico, Práctica 17 — Coeficientes indeterminados (el método no se vio en las clases). Esquema: para $`f=e^{\alpha x}\bigl(P_m(x)\cos\beta x+Q_m(x)\sin\beta x\bigr)`$ se busca una solución particular
```math
y_*=x^se^{\alpha x}\bigl(R_m(x)\cos\beta x+S_m(x)\sin\beta x\bigr),
```
donde $`s`$ es la multiplicidad de $`\alpha+i\beta`$ como raíz de $`P(\lambda)`$ (resonancia cuando $`s>0`$), y $`R_m`$, $`S_m`$ son polinomios de grado $`m`$ con coeficientes desconocidos. Un truco útil, el «desplazamiento»: $`P(D)\bigl(e^{\gamma x}u\bigr)=e^{\gamma x}P(D+\gamma)u`$, donde $`D=\frac{d}{dx}`$; convierte la exponencial del segundo miembro en un polinomio.

## Variante 1

**Enunciado.** $`y'''-y''+y'-y=x^2+x`$.

**Solución.** $`P(\lambda)=(\lambda-1)(\lambda^2+1)`$; $`0`$ no es raíz: $`y_*=Ax^2+Bx+C`$. Sustituimos: $`-2A+2Ax+B-Ax^2-Bx-C=x^2+x`$: $`-A=1`$, $`2A-B=1`$, $`-2A+B-C=0`$; $`A=-1`$, $`B=-3`$, $`C=-1`$.

**Respuesta:** $`y=C_1e^{x}+C_2\cos x+C_3\sin x-x^2-3x-1`$.

**Comprobación.** $`y_*'=-2x-3`$, $`y_*''=-2`$, $`y_*'''=0`$: $`0+2-2x-3+x^2+3x+1=x^2+x`$. ✓

## Variante 2

**Enunciado.** $`y^{IV}-2y'''+2y''-2y'+y=e^{x}`$.

**Solución.** $`P(\lambda)=(\lambda-1)^2(\lambda^2+1)`$; $`\gamma=1`$ es raíz de multiplicidad 2: $`y_*=Ax^2e^{x}`$. Desplazamiento: $`P(D)(e^xu)=e^xP(D+1)u=e^xD^2\bigl((D+1)^2+1\bigr)u`$; para $`u=Ax^2`$: $`D^2u=2A`$, $`(D^2+2D+2)(2A)=4A=1`$, $`A=\dfrac14`$.

**Respuesta:** $`y=(C_1+C_2x)e^{x}+C_3\cos x+C_4\sin x+\dfrac{x^2e^{x}}{4}`$.

**Comprobación.** $`P(D)\Bigl(\dfrac{x^2e^x}{4}\Bigr)=e^x(D^2+2D+2)D^2\dfrac{x^2}{4}=e^x(D^2+2D+2)\dfrac12=e^x`$. ✓

## Variante 3

**Enunciado.** $`y''-2y'+y=x^3`$.

**Solución.** $`(\lambda-1)^2`$; $`0`$ no es raíz: $`y_*=Ax^3+Bx^2+Cx+D`$. Comparando los coeficientes de $`x^3,x^2,x,1`$: $`A=1`$; $`-6A+B=0`$; $`6A-4B+C=0`$; $`2B-2C+D=0`$. De aquí $`B=6`$, $`C=18`$, $`D=24`$.

**Respuesta:** $`y=(C_1+C_2x)e^{x}+x^3+6x^2+18x+24`$.

**Comprobación.** $`y_*'=3x^2+12x+18`$, $`y_*''=6x+12`$: $`6x+12-6x^2-24x-36+x^3+6x^2+18x+24=x^3`$. ✓

## Variante 4

**Enunciado.** $`y^{IV}+y''=x^2+x`$.

**Solución.** $`\lambda^2(\lambda^2+1)`$; $`0`$ es raíz de multiplicidad 2: $`y_*=x^2(Ax^2+Bx+C)`$. Es más cómodo poner $`z=y''`$: $`z''+z=x^2+x`$, $`z=x^2+x-2`$; integrando dos veces, $`y_*=\dfrac{x^4}{12}+\dfrac{x^3}{6}-x^2`$.

**Respuesta:** $`y=C_1+C_2x+C_3\cos x+C_4\sin x+\dfrac{x^4}{12}+\dfrac{x^3}{6}-x^2`$.

**Comprobación.** $`y_*''=x^2+x-2`$, $`y_*^{IV}=2`$: $`2+x^2+x-2=x^2+x`$. ✓

## Variante 5

**Enunciado.** $`y''+y=x^2\sin x`$.

**Solución.** $`\lambda=\pm i`$; $`\gamma=i`$ es raíz simple (resonancia): $`y_*=x\bigl((Ax^2+Bx+C)\cos x+(Dx^2+Ex+F)\sin x\bigr)`$. En forma compleja: $`z''+z=x^2e^{ix}`$, $`y_*=\operatorname{Im}z`$; $`z=e^{ix}u`$: $`u''+2iu'=x^2`$, $`u=ax^3+bx^2+cx`$: $`6ia=1`$, $`6a+4ib=0`$, $`2b+2ic=0`$, es decir, $`a=-\dfrac i6`$, $`b=\dfrac14`$, $`c=\dfrac i4`$. $`\operatorname{Im}\bigl(e^{ix}u\bigr)=\Bigl(\dfrac x4-\dfrac{x^3}{6}\Bigr)\cos x+\dfrac{x^2}{4}\sin x`$.

**Respuesta:** $`y=C_1\cos x+C_2\sin x+\Bigl(\dfrac x4-\dfrac{x^3}{6}\Bigr)\cos x+\dfrac{x^2}{4}\sin x`$.

**Comprobación.** Para $`y=a\cos x+b\sin x`$: $`y''+y=(a''+2b')\cos x+(b''-2a')\sin x`$. Aquí $`a=\dfrac x4-\dfrac{x^3}6`$, $`b=\dfrac{x^2}4`$: $`a''+2b'=-x+x=0`$, $`b''-2a'=\dfrac12-\dfrac12+x^2=x^2`$. ✓

## Variante 6

**Enunciado.** $`y''+2y'+y=x^2e^{-x}\cos x`$.

**Solución.** $`(\lambda+1)^2`$; $`-1\pm i`$ no son raíces: $`y_*=e^{-x}\bigl((Ax^2+Bx+C)\cos x+(Dx^2+Ex+F)\sin x\bigr)`$. El desplazamiento $`y=e^{-x}u`$ da $`u''=x^2\cos x`$; integrando dos veces, $`u=(6-x^2)\cos x+4x\sin x`$ (es decir, $`A=-1`$, $`C=6`$, $`E=4`$, los demás son cero).

**Respuesta:** $`y=e^{-x}\bigl(C_1+C_2x+(6-x^2)\cos x+4x\sin x\bigr)`$.

**Comprobación.** $`u'=2x\cos x+(x^2-2)\sin x`$, $`u''=2\cos x-2x\sin x+2x\sin x+(x^2-2)\cos x=x^2\cos x`$; y $`y''+2y'+y=e^{-x}u''`$. ✓

## Variante 7

**Enunciado.** $`y'''-y=\sin x`$.

**Solución.** $`\lambda^3=1`$: $`\lambda=1`$, $`-\dfrac12\pm\dfrac{\sqrt3}{2}i`$; $`\pm i`$ no son raíces: $`y_*=A\cos x+B\sin x`$, $`y_*'''=A\sin x-B\cos x`$. $`(A-B)\sin x-(A+B)\cos x=\sin x`$: $`A=\dfrac12`$, $`B=-\dfrac12`$.

**Respuesta:** $`y=C_1e^{x}+e^{-x/2}\Bigl(C_2\cos\dfrac{\sqrt3x}{2}+C_3\sin\dfrac{\sqrt3x}{2}\Bigr)+\dfrac{\cos x-\sin x}{2}`$.

**Comprobación.** $`y_*'''=\dfrac{\sin x+\cos x}{2}`$, $`y_*'''-y_*=\dfrac{\sin x+\cos x-\cos x+\sin x}{2}=\sin x`$. ✓

## Variante 8

**Enunciado.** $`y^{IV}-2y''+y=\cos x`$.

**Solución.** $`(\lambda^2-1)^2`$: $`\lambda=\pm1`$ de multiplicidad 2; $`\pm i`$ no son raíces. En la ecuación solo hay derivadas pares, por eso $`y_*=A\cos x`$: $`(1+2+1)A=1`$, $`A=\dfrac14`$.

**Respuesta:** $`y=(C_1+C_2x)e^{x}+(C_3+C_4x)e^{-x}+\dfrac{\cos x}{4}`$.

**Comprobación.** $`y_*^{IV}=\dfrac{\cos x}4`$, $`y_*''=-\dfrac{\cos x}4`$: $`\dfrac{\cos x}{4}+\dfrac{\cos x}{2}+\dfrac{\cos x}{4}=\cos x`$. ✓

## Variante 9

**Enunciado.** $`y'''-3y''+3y'-y=e^{x}\cos2x`$.

**Solución.** $`(\lambda-1)^3`$; $`1\pm2i`$ no son raíces: $`y_*=e^{x}(A\cos2x+B\sin2x)`$. Desplazamiento $`y=e^xu`$: $`u'''=\cos2x`$, $`u=-\dfrac{\sin2x}{8}`$.

**Respuesta:** $`y=e^{x}\Bigl(C_1+C_2x+C_3x^2-\dfrac{\sin2x}{8}\Bigr)`$.

**Comprobación.** $`u'=-\dfrac{\cos2x}4`$, $`u''=\dfrac{\sin2x}2`$, $`u'''=\cos2x`$; $`y'''-3y''+3y'-y=(D-1)^3(e^xu)=e^xu'''`$. ✓

## Variante 10

**Enunciado.** $`y''-4y'+5y=e^{2x}(\sin x+2\cos x)`$.

**Solución.** $`\lambda=2\pm i`$; $`\gamma=2+i`$ es raíz simple (resonancia): $`y_*=xe^{2x}(A\cos x+B\sin x)`$. Desplazamiento $`y=e^{2x}u`$: $`P(D+2)=D^2+1`$, $`u''+u=\sin x+2\cos x`$. Para $`u=x(a\cos x+b\sin x)`$: $`u''+u=2b\cos x-2a\sin x`$, así que $`b=1`$, $`a=-\dfrac12`$.

**Respuesta:** $`y=e^{2x}\Bigl(C_1\cos x+C_2\sin x+x\sin x-\dfrac{x\cos x}{2}\Bigr)`$.

**Comprobación.** $`u=x\bigl(-\tfrac12\cos x+\sin x\bigr)`$: $`u''=\sin x+2\cos x-u`$ (por la fórmula anterior), es decir, $`u''+u=\sin x+2\cos x`$, y $`y''-4y'+5y=e^{2x}(u''+u)`$. ✓
