---
id: idz-05
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Tarea 05 — Ecuaciones exactas

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 05 — Ecuaciones exactas.md`](<../../../diffeq/es/Tareas/Tarea 05 — Ecuaciones exactas.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 05 — Уравнения в полных дифференциалах.md>) · [EN](<../../en/Assignments/Assignment 05 — Exact equations.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 5 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy (`python3 scripts/check_solutions.py`): $`u'_x=M`$ y $`u'_y=N`$. La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva las ecuaciones.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Ecuación exacta, Criterio de ecuación exacta, Resolución de la ecuación exacta, Teorema de la integral de una ecuación exacta. Esquema: $`M\,dx+N\,dy=0`$, comprobar $`M'_y=N'_x`$; $`u=\int M\,dx+\varphi(y)`$, $`\varphi`$ a partir de $`u'_y=N`$; la respuesta es $`u(x,y)=C`$. Comprobación: hallar $`u'_x`$ y $`u'_y`$.

## Variante 1

**Enunciado.** $`x(2x^2+y^2)+y(x^2+2y^2)\,y'=0`$.

**Solución.** $`M=2x^3+xy^2`$, $`N=x^2y+2y^3`$; $`M'_y=2xy=N'_x`$. $`u=\dfrac{x^4}{2}+\dfrac{x^2y^2}{2}+\varphi(y)`$, $`u'_y=x^2y+\varphi'=x^2y+2y^3`$, $`\varphi=\dfrac{y^4}{2}`$.

**Respuesta:** $`x^4+x^2y^2+y^4=C`$.

**Comprobación.** Para $`u=\frac12(x^4+x^2y^2+y^4)`$: $`u'_x=2x^3+xy^2=M`$, $`u'_y=x^2y+2y^3=N`$. ✓

## Variante 2

**Enunciado.** $`(3x^2+6xy^2)\,dx+(6x^2y+4y^3)\,dy=0`$.

**Solución.** $`M'_y=12xy=N'_x`$. $`u=x^3+3x^2y^2+\varphi(y)`$, $`u'_y=6x^2y+\varphi'=6x^2y+4y^3`$, $`\varphi=y^4`$.

**Respuesta:** $`x^3+3x^2y^2+y^4=C`$.

**Comprobación.** $`u'_x=3x^2+6xy^2=M`$, $`u'_y=6x^2y+4y^3=N`$. ✓

## Variante 3

**Enunciado.** $`\left(\dfrac{x}{\sqrt{x^2+y^2}}+\dfrac1x+\dfrac1y\right)dx+\left(\dfrac{y}{\sqrt{x^2+y^2}}+\dfrac1y-\dfrac{x}{y^2}\right)dy=0`$.

**Solución.** $`M'_y=-\dfrac{xy}{(x^2+y^2)^{3/2}}-\dfrac{1}{y^2}=N'_x`$. $`u=\sqrt{x^2+y^2}+\ln|x|+\dfrac xy+\varphi(y)`$, $`u'_y=\dfrac{y}{\sqrt{x^2+y^2}}-\dfrac{x}{y^2}+\varphi'=N`$, $`\varphi'=\dfrac1y`$, $`\varphi=\ln|y|`$.

**Respuesta:** $`\sqrt{x^2+y^2}+\ln|xy|+\dfrac xy=C`$.

**Comprobación.** $`u'_x=\dfrac{x}{\sqrt{x^2+y^2}}+\dfrac1x+\dfrac1y=M`$, $`u'_y=\dfrac{y}{\sqrt{x^2+y^2}}+\dfrac1y-\dfrac{x}{y^2}=N`$. ✓

## Variante 4

**Enunciado.** $`\left(3x^2\operatorname{tg}y-\dfrac{2y^3}{x^3}\right)dx+\left(\dfrac{x^3}{\cos^2y}+4y^3+\dfrac{3y^2}{x^2}\right)dy=0`$.

**Solución.** $`M'_y=\dfrac{3x^2}{\cos^2y}-\dfrac{6y^2}{x^3}=N'_x`$. $`u=x^3\operatorname{tg}y+\dfrac{y^3}{x^2}+\varphi(y)`$, $`u'_y=\dfrac{x^3}{\cos^2y}+\dfrac{3y^2}{x^2}+\varphi'=N`$, $`\varphi=y^4`$.

**Respuesta:** $`x^3\operatorname{tg}y+\dfrac{y^3}{x^2}+y^4=C`$.

**Comprobación.** $`u'_x=3x^2\operatorname{tg}y-\dfrac{2y^3}{x^3}=M`$, $`u'_y=\dfrac{x^3}{\cos^2y}+\dfrac{3y^2}{x^2}+4y^3=N`$. ✓

## Variante 5

**Enunciado.** $`\left(2x+\dfrac{x^2+y^2}{x^2y}\right)dx=\dfrac{x^2+y^2}{xy^2}\,dy`$.

**Solución.** Pasamos todo al primer miembro: $`M=2x+\dfrac1y+\dfrac{y}{x^2}`$, $`N=-\dfrac{x}{y^2}-\dfrac1x`$. $`M'_y=-\dfrac1{y^2}+\dfrac1{x^2}=N'_x`$. $`u=x^2+\dfrac xy-\dfrac yx+\varphi(y)`$, $`u'_y=-\dfrac{x}{y^2}-\dfrac1x+\varphi'=N`$, $`\varphi=0`$.

**Respuesta:** $`x^2+\dfrac xy-\dfrac yx=C`$.

**Comprobación.** $`u'_x=2x+\dfrac1y+\dfrac{y}{x^2}=2x+\dfrac{x^2+y^2}{x^2y}`$, $`u'_y=-\dfrac{x}{y^2}-\dfrac1x=-\dfrac{x^2+y^2}{xy^2}`$. ✓

## Variante 6

**Enunciado.** $`\left(\dfrac{\sin2x}{y}+x\right)dx+\left(y-\dfrac{\sin^2x}{y^2}\right)dy=0`$.

**Solución.** $`M'_y=-\dfrac{\sin2x}{y^2}`$, $`N'_x=-\dfrac{2\sin x\cos x}{y^2}=-\dfrac{\sin2x}{y^2}`$. $`u=\dfrac{\sin^2x}{y}+\dfrac{x^2}{2}+\varphi(y)`$ (porque $`(\sin^2x)'=\sin2x`$), $`u'_y=-\dfrac{\sin^2x}{y^2}+\varphi'=N`$, $`\varphi=\dfrac{y^2}{2}`$.

**Respuesta:** $`\dfrac{\sin^2x}{y}+\dfrac{x^2+y^2}{2}=C`$.

**Comprobación.** $`u'_x=\dfrac{\sin2x}{y}+x=M`$, $`u'_y=-\dfrac{\sin^2x}{y^2}+y=N`$. ✓

## Variante 7

**Enunciado.** $`(3x^2-2x-y)\,dx+(2y-x+3y^2)\,dy=0`$.

**Solución.** $`M'_y=-1=N'_x`$. $`u=x^3-x^2-xy+\varphi(y)`$, $`u'_y=-x+\varphi'=2y-x+3y^2`$, $`\varphi=y^2+y^3`$.

**Respuesta:** $`x^3-x^2-xy+y^2+y^3=C`$.

**Comprobación.** $`u'_x=3x^2-2x-y=M`$, $`u'_y=-x+2y+3y^2=N`$. ✓

## Variante 8

**Enunciado.** $`\left(\dfrac{xy}{\sqrt{1+x^2}}+2xy-\dfrac yx\right)dx+\left(\sqrt{1+x^2}+x^2-\ln x\right)dy=0`$.

**Solución.** $`M'_y=\dfrac{x}{\sqrt{1+x^2}}+2x-\dfrac1x=N'_x`$. Es más fácil integrar $`N`$ respecto de $`y`$: $`u=y\bigl(\sqrt{1+x^2}+x^2-\ln x\bigr)+\varphi(x)`$, $`u'_x=y\Bigl(\dfrac{x}{\sqrt{1+x^2}}+2x-\dfrac1x\Bigr)+\varphi'=M`$, $`\varphi=0`$.

**Respuesta:** $`y\bigl(\sqrt{1+x^2}+x^2-\ln x\bigr)=C`$.

**Comprobación.** $`u'_x=\dfrac{xy}{\sqrt{1+x^2}}+2xy-\dfrac yx=M`$, $`u'_y=\sqrt{1+x^2}+x^2-\ln x=N`$. ✓

## Variante 9

**Enunciado.** $`\dfrac{x\,dx+y\,dy}{\sqrt{x^2+y^2}}+\dfrac{x\,dy-y\,dx}{x^2}=0`$.

**Solución.** $`M=\dfrac{x}{\sqrt{x^2+y^2}}-\dfrac{y}{x^2}`$, $`N=\dfrac{y}{\sqrt{x^2+y^2}}+\dfrac1x`$, $`M'_y=-\dfrac{xy}{(x^2+y^2)^{3/2}}-\dfrac1{x^2}=N'_x`$. Es más rápido observar que $`\dfrac{x\,dx+y\,dy}{\sqrt{x^2+y^2}}=d\sqrt{x^2+y^2}`$, $`\dfrac{x\,dy-y\,dx}{x^2}=d\dfrac yx`$.

**Respuesta:** $`\sqrt{x^2+y^2}+\dfrac yx=C`$.

**Comprobación.** $`u'_x=\dfrac{x}{\sqrt{x^2+y^2}}-\dfrac{y}{x^2}=M`$, $`u'_y=\dfrac{y}{\sqrt{x^2+y^2}}+\dfrac1x=N`$. ✓

## Variante 10

**Enunciado.** $`\left(\sin y+y\sin x+\dfrac1x\right)dx+\left(x\cos y-\cos x+\dfrac1y\right)dy=0`$.

**Solución.** $`M'_y=\cos y+\sin x=N'_x`$. $`u=x\sin y-y\cos x+\ln|x|+\varphi(y)`$, $`u'_y=x\cos y-\cos x+\varphi'=N`$, $`\varphi=\ln|y|`$.

**Respuesta:** $`x\sin y-y\cos x+\ln|xy|=C`$.

**Comprobación.** $`u'_x=\sin y+y\sin x+\dfrac1x=M`$, $`u'_y=x\cos y-\cos x+\dfrac1y=N`$. ✓
