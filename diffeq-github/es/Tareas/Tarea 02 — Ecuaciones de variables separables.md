---
id: idz-02
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Tarea 02 — Ecuaciones de variables separables

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 02 — Ecuaciones de variables separables.md`](<../../../diffeq/es/Tareas/Tarea 02 — Ecuaciones de variables separables.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 02 — Уравнения с разделяющимися переменными.md>) · [EN](<../../en/Assignments/Assignment 02 — Separable equations.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 2 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy (`python3 scripts/check_solutions.py`). La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva las ecuaciones (el problema de Cauchy donde se indica).

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Ecuación de variables separables, Separación de variables, Teorema de la integral de una ecuación con variables separadas.

## Variante 1

**Enunciado.** $`(1+y^2)\,dx+(1+x^2)\,dy=0`$.

**Solución.** Dividimos entre $`(1+x^2)(1+y^2)\neq0`$: $`\dfrac{dx}{1+x^2}+\dfrac{dy}{1+y^2}=0`$, $`\operatorname{arctg}x+\operatorname{arctg}y=C`$. No se pierden soluciones.

**Respuesta:** $`\operatorname{arctg}x+\operatorname{arctg}y=C`$ (equivalentemente, $`x+y=C(1-xy)`$).

**Comprobación.** $`d(\operatorname{arctg}x+\operatorname{arctg}y)=\dfrac{dx}{1+x^2}+\dfrac{dy}{1+y^2}=\dfrac{(1+y^2)\,dx+(1+x^2)\,dy}{(1+x^2)(1+y^2)}=0`$ en virtud de la ecuación. ✓

## Variante 2

**Enunciado.** $`(1+y^2)\,dx+xy\,dy=0`$.

**Solución.** Dividimos entre $`x(1+y^2)`$: $`\dfrac{dx}{x}+\dfrac{y\,dy}{1+y^2}=0`$, $`\ln|x|+\dfrac12\ln(1+y^2)=c`$, $`x^2(1+y^2)=C`$. Dividimos entre $`x`$: $`x=0`$ es solución ($`dx=0`$, $`xy\,dy=0`$); queda incluida con $`C=0`$.

**Respuesta:** $`x^2(1+y^2)=C`$ ($`C\ge0`$; con $`C=0`$, la recta $`x=0`$).

**Comprobación.** $`d\bigl(x^2(1+y^2)\bigr)=2x(1+y^2)\,dx+2x^2y\,dy=2x\bigl[(1+y^2)\,dx+xy\,dy\bigr]=0`$. ✓

## Variante 3

**Enunciado.** $`y'\sin x-y\cos x=0`$, $`y(\pi/2)=1`$.

**Solución.** $`\dfrac{dy}{y}=\dfrac{\cos x}{\sin x}\,dx`$, $`\ln|y|=\ln|\sin x|+c`$, $`y=C\sin x`$ ($`y=0`$ queda incluida con $`C=0`$). $`y(\pi/2)=C=1`$.

**Respuesta:** $`y=\sin x`$.

**Comprobación.** $`y'\sin x-y\cos x=\cos x\sin x-\sin x\cos x=0`$, $`y(\pi/2)=1`$. ✓

## Variante 4

**Enunciado.** $`(1+y^2)\,dx=x\,dy`$.

**Solución.** $`\dfrac{dx}{x}=\dfrac{dy}{1+y^2}`$, $`\operatorname{arctg}y=\ln|x|+C`$, $`y=\operatorname{tg}\bigl(\ln|x|+C\bigr)`$. Dividimos entre $`x`$: $`x=0`$ es solución ($`dx=0`$, $`x\,dy=0`$).

**Respuesta:** $`y=\operatorname{tg}\bigl(\ln|x|+C\bigr)`$; $`x=0`$.

**Comprobación.** $`y'=\dfrac{1}{x\cos^2(\ln|x|+C)}=\dfrac{1+y^2}{x}`$, es decir, $`x\,y'=1+y^2`$. ✓

## Variante 5

**Enunciado.** $`x\sqrt{1+y^2}+yy'\sqrt{1+x^2}=0`$.

**Solución.** Dividimos entre $`\sqrt{1+x^2}\sqrt{1+y^2}>0`$: $`\dfrac{x\,dx}{\sqrt{1+x^2}}+\dfrac{y\,dy}{\sqrt{1+y^2}}=0`$, $`\sqrt{1+x^2}+\sqrt{1+y^2}=C`$. No se pierden soluciones.

**Respuesta:** $`\sqrt{1+x^2}+\sqrt{1+y^2}=C`$.

**Comprobación.** Derivamos: $`\dfrac{x}{\sqrt{1+x^2}}+\dfrac{yy'}{\sqrt{1+y^2}}=0`$; al multiplicar por $`\sqrt{1+x^2}\sqrt{1+y^2}`$ se obtiene la ecuación. ✓

## Variante 6

**Enunciado.** $`x\sqrt{1-y^2}\,dx+y\sqrt{1-x^2}\,dy=0`$, $`y(0)=1`$.

**Solución.**
1. Para $`|x|<1`$, $`|y|<1`$ dividimos entre $`\sqrt{1-x^2}\sqrt{1-y^2}`$: $`\dfrac{x\,dx}{\sqrt{1-x^2}}+\dfrac{y\,dy}{\sqrt{1-y^2}}=0`$, $`\sqrt{1-x^2}+\sqrt{1-y^2}=C`$.
2. Dividimos entre $`\sqrt{1-y^2}`$: $`y=\pm1`$ son soluciones ($`dy=0`$, $`x\cdot0\cdot dx=0`$). También dividimos entre $`\sqrt{1-x^2}`$: las rectas $`x=\pm1`$ también son curvas integrales ($`dx=0`$, $`y\cdot0\cdot dy=0`$).
3. La condición $`y(0)=1`$: en la integral general $`1+0=C`$, $`C=1`$: $`\sqrt{1-y^2}=1-\sqrt{1-x^2}`$, de donde $`y^2=x^2-1+2\sqrt{1-x^2}`$. Pero por el punto $`(0,1)`$ pasa también la solución $`y=1`$.
4. La unicidad falla: $`f(x,y)=-\dfrac{x\sqrt{1-y^2}}{y\sqrt{1-x^2}}`$ y $`f'_y`$ no está acotada cuando $`y\to1`$.

**Respuesta:** el problema de Cauchy tiene (al menos) dos soluciones: $`y=1`$ y $`y=\sqrt{2\sqrt{1-x^2}+x^2-1}`$ (la curva $`\sqrt{1-x^2}+\sqrt{1-y^2}=1`$); la integral general de la ecuación es $`\sqrt{1-x^2}+\sqrt{1-y^2}=C`$, las soluciones singulares son $`y=\pm1`$, y también las rectas $`x=\pm1`$.

**Comprobación.** $`y=1`$: $`x\cdot0+1\cdot\sqrt{1-x^2}\cdot0=0`$. ✓ Para la segunda curva $`s=\sqrt{1-x^2}`$, $`y^2=2s+x^2-1`$, $`1-y^2=(1-s)^2`$, $`yy'=s'+x=x-\dfrac xs`$, por tanto $`y\sqrt{1-x^2}\,y'=s\Bigl(x-\dfrac xs\Bigr)=sx-x=-x(1-s)=-x\sqrt{1-y^2}`$. ✓ $`y(0)=1`$. ✓

## Variante 7

**Enunciado.** $`e^{-y}(1+y')=1`$.

**Solución.** $`1+y'=e^{y}`$, $`y'=e^{y}-1`$. $`y=0`$ es solución. Si no, $`\dfrac{dy}{e^{y}-1}=dx`$; $`\displaystyle\int\frac{dy}{e^y-1}=\int\frac{e^{-y}\,dy}{1-e^{-y}}=\ln\bigl|1-e^{-y}\bigr|`$. Así, $`\ln|1-e^{-y}|=x+c`$, $`1-e^{-y}=Ce^{x}`$, $`y=-\ln(1-Ce^{x})`$; $`y=0`$ queda incluida con $`C=0`$.

**Respuesta:** $`y=-\ln\bigl(1-Ce^{x}\bigr)`$.

**Comprobación.** $`y'=\dfrac{Ce^x}{1-Ce^x}`$, $`1+y'=\dfrac{1}{1-Ce^x}=e^{y}`$, es decir, $`e^{-y}(1+y')=1`$. ✓

## Variante 8

**Enunciado.** $`y\ln y\,dx+x\,dy=0`$, $`y(1)=1`$.

**Solución.** $`\dfrac{dx}{x}+\dfrac{dy}{y\ln y}=0`$, $`\ln|x|+\ln|\ln y|=c`$, $`x\ln y=C`$, $`y=e^{C/x}`$. Dividimos entre $`\ln y`$: $`y=1`$ es solución (incluida con $`C=0`$). $`y(1)=1`$: $`1\cdot\ln1=C`$, $`C=0`$.

**Respuesta:** $`y=1`$ (la solución general es $`y=e^{C/x}`$).

**Comprobación.** $`y=1`$: $`1\cdot\ln1\,dx+x\cdot0=0`$, $`y(1)=1`$. ✓ General: $`y'=-\dfrac{C}{x^2}e^{C/x}`$, $`y\ln y+xy'=e^{C/x}\dfrac Cx-\dfrac Cx e^{C/x}=0`$. ✓ La solución es única: $`f=-\dfrac{y\ln y}{x}`$ es suave cerca de $`(1,1)`$.

## Variante 9

**Enunciado.** $`y'=a^{x+y}`$, $`a>0`$, $`a\neq1`$.

**Solución.** $`a^{-y}\,dy=a^{x}\,dx`$, $`-\dfrac{a^{-y}}{\ln a}=\dfrac{a^{x}}{\ln a}-\dfrac{C}{\ln a}`$, es decir, $`a^{x}+a^{-y}=C`$. No se pierden soluciones: $`a^{y}\neq0`$.

**Respuesta:** $`a^{x}+a^{-y}=C`$, es decir, $`y=-\log_a\bigl(C-a^{x}\bigr)`$.

**Comprobación.** Derivamos $`a^x+a^{-y}=C`$: $`a^x\ln a-a^{-y}\ln a\cdot y'=0`$, $`y'=a^{x+y}`$. ✓

## Variante 10

**Enunciado.** $`e^{y}(1+x^2)\,dy-2x(1+e^{y})\,dx=0`$.

**Solución.** $`\dfrac{e^{y}\,dy}{1+e^{y}}=\dfrac{2x\,dx}{1+x^2}`$, $`\ln(1+e^{y})=\ln(1+x^2)+\ln C`$, $`1+e^{y}=C(1+x^2)`$. No se pierden soluciones.

**Respuesta:** $`1+e^{y}=C(1+x^2)`$, es decir, $`y=\ln\bigl(C(1+x^2)-1\bigr)`$.

**Comprobación.** Derivamos: $`e^{y}y'=2Cx=\dfrac{2x(1+e^{y})}{1+x^2}`$, es decir, $`e^{y}(1+x^2)y'=2x(1+e^{y})`$. ✓
