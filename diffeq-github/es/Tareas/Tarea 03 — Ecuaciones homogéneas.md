---
id: idz-03
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Tarea 03 — Ecuaciones homogéneas

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 03 — Ecuaciones homogéneas.md`](<../../../diffeq/es/Tareas/Tarea 03 — Ecuaciones homogéneas.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 03 — Однородные уравнения.md>) · [EN](<../../en/Assignments/Assignment 03 — Homogeneous equations.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 3 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy (`python3 scripts/check_solutions.py`). La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva las ecuaciones.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Práctica 03 — Ecuaciones homogéneas (este tema no está en las clases). Esquema: $`y'=f\bigl(\tfrac yx\bigr)`$, cambio $`y=ux`$, $`y'=u+xu'`$, y después separación de variables en $`xu'=f(u)-u`$; las raíces de $`f(u)=u`$ dan las soluciones $`y=u_0x`$. Si hay términos independientes, primero se traslada el origen al punto de intersección de las rectas.

## Variante 1

**Enunciado.** $`xy'=y+x\cos^2\dfrac xy`$.

> [!WARNING]
> **Probable errata en el enunciado**
>
> Con $`\cos^2\dfrac xy`$ la ecuación es homogénea, pero tras separar las variables queda la integral $`\displaystyle\int\frac{du}{\cos^2(1/u)}`$, que no es elemental. En el problema habitual aparece $`\cos^2\dfrac yx`$. Abajo se resuelven las dos versiones; conviene cotejar el enunciado con el original.

**Solución (tal como está escrito).**
1. $`y'=\dfrac yx+\cos^2\dfrac xy`$; $`y=ux`$: $`u+xu'=u+\cos^2\dfrac1u`$, es decir, $`xu'=\cos^2\dfrac1u`$.
2. Ceros del segundo miembro: $`\cos\dfrac1u=0`$, $`\dfrac1u=\dfrac\pi2+\pi n`$ dan las soluciones $`y=\dfrac{x}{\pi/2+\pi n}`$, $`n\in\mathbb Z`$.
3. Si no, $`\dfrac{du}{\cos^2(1/u)}=\dfrac{dx}{x}`$: respuesta en cuadraturas.

**Respuesta:** $`\displaystyle\int^{y/x}\frac{du}{\cos^2(1/u)}=\ln|x|+C`$; $`y=\dfrac{x}{\pi/2+\pi n}`$, $`n\in\mathbb Z`$.

**Comprobación.** Las rectas: $`y'=\dfrac yx`$, $`xy'=y`$, y $`\cos^2\dfrac xy=\cos^2\bigl(\tfrac\pi2+\pi n\bigr)=0`$. ✓ La cuadratura: si $`F'(u)=\dfrac{1}{\cos^2(1/u)}`$ y $`F\bigl(\tfrac yx\bigr)-\ln|x|=C`$, entonces $`F'\cdot\dfrac{xy'-y}{x^2}=\dfrac1x`$, es decir, $`xy'-y=x\cos^2\dfrac xy`$. ✓

**Solución (para $`xy'=y+x\cos^2\dfrac yx`$).** $`xu'=\cos^2u`$; $`\cos u=0`$ da $`y=\bigl(\tfrac\pi2+\pi n\bigr)x`$; si no, $`\dfrac{du}{\cos^2u}=\dfrac{dx}{x}`$, $`\operatorname{tg}u=\ln|x|+C`$.

**Respuesta:** $`\operatorname{tg}\dfrac yx=\ln|x|+C`$, es decir, $`y=x\operatorname{arctg}\bigl(\ln|x|+C\bigr)`$; $`y=\bigl(\tfrac\pi2+\pi n\bigr)x`$.

**Comprobación.** $`y'=\operatorname{arctg}L+\dfrac{1}{1+L^2}`$, donde $`L=\ln|x|+C`$; $`\cos^2\dfrac yx=\cos^2(\operatorname{arctg}L)=\dfrac1{1+L^2}`$, por tanto $`xy'=y+x\cos^2\dfrac yx`$. ✓

## Variante 2

**Enunciado.** $`(x-y)\,dx+x\,dy=0`$.

**Solución.** $`y'=\dfrac{y-x}{x}=u-1`$; $`u+xu'=u-1`$, $`xu'=-1`$, $`u=C-\ln|x|`$. La recta $`x=0`$ es solución de la forma simétrica ($`dx=0`$, $`x\,dy=0`$).

**Respuesta:** $`y=x\bigl(C-\ln|x|\bigr)`$; $`x=0`$.

**Comprobación.** $`y'=C-\ln|x|-1`$; $`(x-y)+xy'=x-Cx+x\ln|x|+Cx-x\ln|x|-x=0`$. ✓

## Variante 3

**Enunciado.** $`xy'=y(\ln y-\ln x)`$.

**Solución.** $`y'=\dfrac yx\ln\dfrac yx=u\ln u`$ ($`u>0`$); $`xu'=u(\ln u-1)`$. Para $`\ln u\neq1`$: $`\dfrac{du}{u(\ln u-1)}=\dfrac{dx}{x}`$, $`\ln|\ln u-1|=\ln|x|+c`$, $`\ln u=1+Cx`$. La solución $`u=e`$ ($`y=ex`$) queda incluida con $`C=0`$.

**Respuesta:** $`y=xe^{1+Cx}`$.

**Comprobación.** $`y'=e^{1+Cx}(1+Cx)`$, $`xy'=y(1+Cx)`$; $`\ln y-\ln x=\ln\dfrac yx=1+Cx`$. ✓

## Variante 4

**Enunciado.** $`x^2\,dy=(y^2-xy+x^2)\,dx`$.

**Solución.** $`y'=u^2-u+1`$; $`xu'=u^2-2u+1=(u-1)^2`$. $`u=1`$ ($`y=x`$) es solución. Si no, $`\dfrac{du}{(u-1)^2}=\dfrac{dx}{x}`$, $`-\dfrac{1}{u-1}=\ln|x|+C`$, $`u=1-\dfrac{1}{\ln|x|+C}`$.

**Respuesta:** $`y=x-\dfrac{x}{\ln|x|+C}`$; $`y=x`$.

**Comprobación.** Sea $`L=\ln|x|+C`$: $`y'=1-\dfrac1L+\dfrac1{L^2}`$; con $`u=1-\dfrac1L`$: $`u^2-u+1=1-\dfrac1L+\dfrac1{L^2}`$. ✓ $`y=x`$: $`x^2=x^2-x^2+x^2`$. ✓

## Variante 5

**Enunciado.** $`xy'=y+\sqrt{y^2-x^2}`$.

**Solución.**
1. Para $`x>0`$: $`y=ux`$, $`xu'=\sqrt{u^2-1}`$. $`u=\pm1`$ ($`y=\pm x`$) son soluciones.
2. Si no, $`\dfrac{du}{\sqrt{u^2-1}}=\dfrac{dx}{x}`$, $`\ln\bigl|u+\sqrt{u^2-1}\bigr|=\ln|x|+c`$, $`u+\sqrt{u^2-1}=Cx`$, es decir, $`y+\sqrt{y^2-x^2}=Cx^2`$.
3. Como $`\bigl(y+\sqrt{y^2-x^2}\bigr)\bigl(y-\sqrt{y^2-x^2}\bigr)=x^2`$, esto equivale a $`y-\sqrt{y^2-x^2}=\dfrac1C`$. Escrita así, la integral sirve también para $`x<0`$ (véase la comprobación).
4. Explícitamente: $`y^2-x^2=(y-C)^2`$, $`y=\dfrac{x^2+C^2}{2C}`$ con la condición $`y\ge C`$. Las rectas $`y=\pm x`$ son envolventes de estas parábolas (soluciones singulares).

**Respuesta:** $`y-\sqrt{y^2-x^2}=C`$, es decir, $`y=\dfrac{x^2+C^2}{2C}`$ (donde $`y\ge C`$); soluciones singulares $`y=\pm x`$.

**Comprobación.** De $`y-\sqrt{y^2-x^2}=C`$: $`y'-\dfrac{yy'-x}{\sqrt{y^2-x^2}}=0`$, de donde $`y'=\dfrac{x}{y-\sqrt{y^2-x^2}}=\dfrac xC`$, y $`y+\sqrt{y^2-x^2}=\dfrac{x^2}{y-\sqrt{y^2-x^2}}=\dfrac{x^2}{C}=xy'`$. ✓ $`y=\pm x`$: $`xy'=\pm x=y+0`$. ✓

## Variante 6

**Enunciado.** $`2x^2y'=x^2+y^2`$.

**Solución.** $`y'=\dfrac{1+u^2}{2}`$; $`xu'=\dfrac{(u-1)^2}{2}`$. $`u=1`$ ($`y=x`$) es solución. Si no, $`\dfrac{2\,du}{(u-1)^2}=\dfrac{dx}{x}`$, $`-\dfrac{2}{u-1}=\ln|x|+C`$, $`u=1-\dfrac{2}{\ln|x|+C}`$.

**Respuesta:** $`y=x-\dfrac{2x}{\ln|x|+C}`$; $`y=x`$.

**Comprobación.** $`L=\ln|x|+C`$: $`y'=1-\dfrac2L+\dfrac2{L^2}`$; con $`u=1-\dfrac2L`$: $`\dfrac{1+u^2}{2}=\dfrac{2-\frac4L+\frac4{L^2}}{2}=1-\dfrac2L+\dfrac2{L^2}`$. ✓

## Variante 7

**Enunciado.** $`(4x-3y)\,dx+(2y-3x)\,dy=0`$.

**Solución.** $`y'=\dfrac{3u-4}{2u-3}`$; $`xu'=\dfrac{3u-4}{2u-3}-u=-\dfrac{2(u-1)(u-2)}{2u-3}`$. Como $`\dfrac{2u-3}{(u-1)(u-2)}=\dfrac1{u-1}+\dfrac1{u-2}`$: $`\ln|(u-1)(u-2)|=-2\ln|x|+c`$, $`(u-1)(u-2)x^2=C`$, es decir, $`(y-x)(y-2x)=C`$. Las rectas $`y=x`$, $`y=2x`$ ($`u=1,2`$) quedan incluidas con $`C=0`$. (La ecuación también es exacta: $`M'_y=N'_x=-3`$.)

**Respuesta:** $`y^2-3xy+2x^2=C`$.

**Comprobación.** $`d(2x^2-3xy+y^2)=(4x-3y)\,dx+(2y-3x)\,dy`$. ✓

## Variante 8

**Enunciado.** $`(y-x)\,dx+(y+x)\,dy=0`$.

**Solución.** $`y'=\dfrac{1-u}{1+u}`$; $`xu'=\dfrac{1-2u-u^2}{1+u}`$; $`\dfrac{(1+u)\,du}{1-2u-u^2}=\dfrac{dx}{x}`$, $`-\dfrac12\ln|1-2u-u^2|=\ln|x|+c`$, $`x^2(1-2u-u^2)=C`$. Las rectas $`y=(-1\pm\sqrt2)x`$ (raíces de $`1-2u-u^2=0`$) quedan incluidas con $`C=0`$.

**Respuesta:** $`x^2-2xy-y^2=C`$.

**Comprobación.** $`d(x^2-2xy-y^2)=(2x-2y)\,dx-(2x+2y)\,dy=-2\bigl[(y-x)\,dx+(y+x)\,dy\bigr]=0`$. ✓

## Variante 9

**Enunciado.** $`x+y-2+(1-x)\,y'=0`$.

**Solución.** Las rectas $`x+y-2=0`$ y $`1-x=0`$ se cortan en $`(1,1)`$. Cambio $`x=\xi+1`$, $`y=\eta+1`$: $`\xi+\eta-\xi\eta'=0`$, $`\eta'=1+\dfrac\eta\xi`$. $`\eta=u\xi`$: $`\xi u'=1`$, $`u=\ln|\xi|+C`$. La recta $`x=1`$ es solución de la forma simétrica. (La ecuación también es lineal: $`y'+\dfrac{y}{1-x}=\dfrac{2-x}{1-x}`$.)

**Respuesta:** $`y=1+(x-1)\bigl(\ln|x-1|+C\bigr)`$; $`x=1`$.

**Comprobación.** $`y'=\ln|x-1|+C+1`$; $`(1-x)y'=-(x-1)\bigl(\ln|x-1|+C\bigr)-(x-1)`$, $`x+y-2=(x-1)+(x-1)\bigl(\ln|x-1|+C\bigr)`$; la suma es cero. ✓

## Variante 10

**Enunciado.** $`(x+y-2)\,dx+(x-y+4)\,dy=0`$.

**Solución.** Las rectas $`x+y=2`$, $`x-y=-4`$ se cortan en $`(-1,3)`$. Cambio $`x=\xi-1`$, $`y=\eta+3`$: $`(\xi+\eta)\,d\xi+(\xi-\eta)\,d\eta=0`$, $`\eta'=\dfrac{1+u}{u-1}`$. $`\xi u'=\dfrac{1+2u-u^2}{u-1}`$; $`\dfrac{(u-1)\,du}{1+2u-u^2}=\dfrac{d\xi}{\xi}`$, $`-\dfrac12\ln|1+2u-u^2|=\ln|\xi|+c`$, $`\xi^2+2\xi\eta-\eta^2=C`$. Volvemos a $`(x+1)^2+2(x+1)(y-3)-(y-3)^2=C`$, que al desarrollar los paréntesis (la constante $`-14`$ pasa a $`C`$) da la respuesta. (La ecuación también es exacta: $`M'_y=N'_x=1`$.)

**Respuesta:** $`x^2+2xy-y^2-4x+8y=C`$.

**Comprobación.** $`d(x^2+2xy-y^2-4x+8y)=(2x+2y-4)\,dx+(2x-2y+8)\,dy=2\bigl[(x+y-2)\,dx+(x-y+4)\,dy\bigr]=0`$. ✓
