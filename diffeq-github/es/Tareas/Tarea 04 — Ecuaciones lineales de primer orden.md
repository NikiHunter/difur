---
id: idz-04
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Tarea 04 — Ecuaciones lineales de primer orden

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 04 — Ecuaciones lineales de primer orden.md`](<../../../diffeq/es/Tareas/Tarea 04 — Ecuaciones lineales de primer orden.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 04 — Линейные уравнения первого порядка.md>) · [EN](<../../en/Assignments/Assignment 04 — First-order linear equations.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 4 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy (`python3 scripts/check_solutions.py`). La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva las ecuaciones (el problema de Cauchy donde se indica).

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Ecuación lineal de primer orden, Resolución de la ecuación lineal de primer orden. Esquema: $`y'+p(x)y=q(x)`$; la solución de la homogénea $`y=Ce^{-\int p\,dx}`$; la variación de la constante $`C=C(x)`$ da $`C'e^{-\int p\,dx}=q`$.

## Variante 1

**Enunciado.** $`y'+2y=e^{-x}`$.

**Solución.** Homogénea: $`y=Ce^{-2x}`$. Variación: $`C'e^{-2x}=e^{-x}`$, $`C'=e^{x}`$, $`C=e^{x}+C_1`$.

**Respuesta:** $`y=Ce^{-2x}+e^{-x}`$.

**Comprobación.** $`y'=-2Ce^{-2x}-e^{-x}`$, $`y'+2y=-e^{-x}+2e^{-x}=e^{-x}`$. ✓

## Variante 2

**Enunciado.** $`x^2+xy'=y`$, $`y(1)=0`$.

**Solución.** $`y'-\dfrac yx=-x`$. Homogénea: $`y=Cx`$. Variación: $`C'x=-x`$, $`C=-x+C_1`$, $`y=C_1x-x^2`$. De $`y(1)=C_1-1=0`$: $`C_1=1`$.

**Respuesta:** $`y=x-x^2`$ (la solución general es $`y=Cx-x^2`$).

**Comprobación.** $`y'=1-2x`$, $`x^2+x(1-2x)=x-x^2=y`$; $`y(1)=0`$. ✓

## Variante 3

**Enunciado.** $`y'-2xy=2xe^{x^2}`$.

**Solución.** Homogénea: $`y=Ce^{x^2}`$. Variación: $`C'e^{x^2}=2xe^{x^2}`$, $`C=x^2+C_1`$.

**Respuesta:** $`y=e^{x^2}\bigl(x^2+C\bigr)`$.

**Comprobación.** $`y'=2xe^{x^2}(x^2+C)+2xe^{x^2}=2xy+2xe^{x^2}`$. ✓

## Variante 4

**Enunciado.** $`y'+2xy=e^{-x^2}`$.

**Solución.** Homogénea: $`y=Ce^{-x^2}`$. Variación: $`C'e^{-x^2}=e^{-x^2}`$, $`C=x+C_1`$.

**Respuesta:** $`y=e^{-x^2}(x+C)`$.

**Comprobación.** $`y'=-2xe^{-x^2}(x+C)+e^{-x^2}=-2xy+e^{-x^2}`$. ✓

## Variante 5

**Enunciado.** $`y'\cos x-y\sin x=2x`$, $`y(0)=0`$.

**Solución.** $`y'-y\operatorname{tg}x=\dfrac{2x}{\cos x}`$. Homogénea: $`\dfrac{dy}{y}=\operatorname{tg}x\,dx`$, $`y=\dfrac{C}{\cos x}`$. Variación: $`\dfrac{C'}{\cos x}=\dfrac{2x}{\cos x}`$, $`C=x^2+C_1`$. (Más corto: el primer miembro es $`(y\cos x)'`$.) De $`y(0)=C_1=0`$.

**Respuesta:** $`y=\dfrac{x^2}{\cos x}`$ (la solución general es $`y=\dfrac{x^2+C}{\cos x}`$).

**Comprobación.** $`y'=\dfrac{2x\cos x+x^2\sin x}{\cos^2x}`$, $`y'\cos x-y\sin x=2x+\dfrac{x^2\sin x}{\cos x}-\dfrac{x^2\sin x}{\cos x}=2x`$; $`y(0)=0`$. ✓

## Variante 6

**Enunciado.** $`xy'-2y=x^3\cos x`$.

**Solución.** $`y'-\dfrac2xy=x^2\cos x`$. Homogénea: $`y=Cx^2`$. Variación: $`C'x^2=x^2\cos x`$, $`C=\sin x+C_1`$.

**Respuesta:** $`y=x^2(\sin x+C)`$.

**Comprobación.** $`y'=2x(\sin x+C)+x^2\cos x`$, $`xy'-2y=x^3\cos x`$. ✓

## Variante 7

**Enunciado.** $`y'-y\operatorname{tg}x=\dfrac{1}{\cos^3x}`$, $`y(0)=0`$.

**Solución.** Homogénea: $`y=\dfrac{C}{\cos x}`$. Variación: $`\dfrac{C'}{\cos x}=\dfrac{1}{\cos^3x}`$, $`C'=\dfrac{1}{\cos^2x}`$, $`C=\operatorname{tg}x+C_1`$. De $`y(0)=C_1=0`$.

**Respuesta:** $`y=\dfrac{\operatorname{tg}x}{\cos x}=\dfrac{\sin x}{\cos^2x}`$ (la solución general es $`y=\dfrac{\operatorname{tg}x+C}{\cos x}`$).

**Comprobación.** $`y'=\dfrac{\cos^2x+2\sin^2x}{\cos^3x}`$, $`y\operatorname{tg}x=\dfrac{\sin^2x}{\cos^3x}`$, la diferencia es $`\dfrac{\cos^2x+\sin^2x}{\cos^3x}=\dfrac1{\cos^3x}`$; $`y(0)=0`$. ✓

## Variante 8

**Enunciado.** $`y'x\ln x-y=3x^3\ln^2x`$.

**Solución.** $`y'-\dfrac{y}{x\ln x}=3x^2\ln x`$. Homogénea: $`\dfrac{dy}{y}=\dfrac{dx}{x\ln x}`$, $`y=C\ln x`$. Variación: $`C'\ln x=3x^2\ln x`$, $`C=x^3+C_1`$.

**Respuesta:** $`y=(x^3+C)\ln x`$.

**Comprobación.** $`y'=3x^2\ln x+\dfrac{x^3+C}{x}`$, $`x\ln x\cdot y'-y=3x^3\ln^2x+(x^3+C)\ln x-(x^3+C)\ln x=3x^3\ln^2x`$. ✓

## Variante 9

**Enunciado.** $`(2x-y^2)\,y'=2y`$.

**Solución.** La ecuación es lineal respecto de $`x(y)`$: $`\dfrac{dx}{dy}=\dfrac{2x-y^2}{2y}`$, es decir, $`x'-\dfrac xy=-\dfrac y2`$. Homogénea: $`x=Cy`$. Variación: $`C'y=-\dfrac y2`$, $`C=-\dfrac y2+C_1`$. Al pasar a $`x(y)`$ dividimos entre $`y`$: $`y=0`$ también es solución ($`y'=0`$, $`2x\cdot0=0`$).

**Respuesta:** $`x=Cy-\dfrac{y^2}{2}`$; $`y=0`$.

**Comprobación.** $`\dfrac{dx}{dy}=C-y`$, $`y'=\dfrac1{C-y}`$; $`(2x-y^2)\,y'=\dfrac{2Cy-2y^2}{C-y}=2y`$. ✓

## Variante 10

**Enunciado.** $`y'+y\cos x=\cos x`$, $`y(0)=1`$.

**Solución.** Homogénea: $`y=Ce^{-\sin x}`$. Variación: $`C'e^{-\sin x}=\cos x`$, $`C=e^{\sin x}+C_1`$, $`y=1+C_1e^{-\sin x}`$. De $`y(0)=1+C_1=1`$: $`C_1=0`$.

**Respuesta:** $`y=1`$ (la solución general es $`y=1+Ce^{-\sin x}`$).

**Comprobación.** $`y=1`$: $`0+\cos x=\cos x`$, $`y(0)=1`$. ✓ General: $`y'=-C\cos x\,e^{-\sin x}=\cos x\,(1-y)`$. ✓
