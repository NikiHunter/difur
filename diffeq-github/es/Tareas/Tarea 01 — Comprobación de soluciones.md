---
id: idz-01
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/first-order
added_by: claude
---
# Tarea 01 — Comprobación de soluciones

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 01 — Comprobación de soluciones.md`](<../../../diffeq/es/Tareas/Tarea 01 — Comprobación de soluciones.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 01 — Проверка решений.md>) · [EN](<../../en/Assignments/Assignment 01 — Checking solutions.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 1 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada conclusión está comprobada con sympy (`python3 scripts/check_solutions.py`).

**Tarea.** Averigüe si las funciones indicadas son soluciones (o integrales) de las ecuaciones diferenciales dadas.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Solución de una EDO en un intervalo, Integral de una ecuación en forma simétrica, Integral general.

Cómo comprobar: una función explícita $`y=\varphi(x)`$ se sustituye en la ecuación; una relación $`\Phi(x,y)=C`$ se deriva, se despeja $`y'`$ y se compara con la ecuación; una curva paramétrica $`x=x(t)`$, $`y=y(t)`$ se comprueba con $`y'=\dfrac{y'_t}{x'_t}`$.

## Variante 1

**Enunciado.** $`xy'=2y`$, $`y=5x^2`$.

$`y'=10x`$, $`xy'=10x^2=2\cdot5x^2=2y`$.

**Respuesta:** sí, $`y=5x^2`$ es solución en toda la recta.

## Variante 2

**Enunciado.** $`(x+y)\,dx+x\,dy=0`$, $`y=\dfrac{C^2-x^2}{2x}`$.

$`y=\dfrac{C^2}{2x}-\dfrac x2`$, $`y'=-\dfrac{C^2}{2x^2}-\dfrac12`$. La ecuación: $`x+y+xy'=x+\dfrac{C^2}{2x}-\dfrac x2-\dfrac{C^2}{2x}-\dfrac x2=0`$.

**Respuesta:** sí, es solución para $`x\neq0`$ (para todo $`C`$).

## Variante 3

**Enunciado.** $`xy\,dx+\sqrt{1-x^2}\,dy=0`$, $`y=Ce^{\sqrt{1-x^2}}`$.

$`y'=Ce^{\sqrt{1-x^2}}\cdot\dfrac{-x}{\sqrt{1-x^2}}`$, por tanto $`\sqrt{1-x^2}\,y'=-xy`$, y $`xy+\sqrt{1-x^2}\,y'=0`$.

**Respuesta:** sí, es solución en el intervalo $`-1<x<1`$.

## Variante 4

**Enunciado.** $`xy'-y+x\sqrt{x^2-y^2}=0`$, $`\arcsin\dfrac yx=C-x`$.

Derivamos: $`\dfrac{1}{\sqrt{1-y^2/x^2}}\cdot\dfrac{xy'-y}{x^2}=-1`$. Como $`\sqrt{1-\frac{y^2}{x^2}}=\dfrac{\sqrt{x^2-y^2}}{|x|}`$, obtenemos $`xy'-y=-|x|\sqrt{x^2-y^2}`$.

- Para $`x>0`$ es exactamente la ecuación $`xy'-y+x\sqrt{x^2-y^2}=0`$.
- Para $`x<0`$ se obtiene $`xy'-y-x\sqrt{x^2-y^2}=0`$, otra ecuación.

**Respuesta:** sí, es una integral de la ecuación en el dominio $`x>0`$, $`|y|<x`$; para $`x<0`$, no.

## Variante 5

**Enunciado.** $`(x+2y)\,y'=2x-y`$, $`x^2-xy+y^2=C^2`$.

Derivamos: $`2x-y-xy'+2yy'=0`$, $`y'=\dfrac{y-2x}{2y-x}`$. De la ecuación, $`y'=\dfrac{2x-y}{x+2y}`$. Estas expresiones coinciden solo si $`(y-2x)(x+2y)=(2x-y)(2y-x)`$, es decir, $`(2x-y)\cdot4y=0`$, que no es una identidad.

**Respuesta:** no, no es una integral. (Una integral de esta ecuación es $`x^2-xy-y^2=C`$: $`M=y-2x`$, $`N=x+2y`$, $`M'_y=N'_x=1`$.)

## Variante 6

**Enunciado.** $`(x-y+1)\,y'=1`$, $`y=x+Ce^{y}`$.

Derivamos: $`y'=1+Ce^{y}y'`$, $`y'(1-Ce^{y})=1`$. Pero $`Ce^{y}=y-x`$, por tanto $`1-Ce^{y}=x-y+1`$, y $`(x-y+1)\,y'=1`$.

**Respuesta:** sí, es una integral (la integral general $`(y-x)e^{-y}=C`$).

## Variante 7

**Enunciado.** $`y-xy'=\dfrac{y'}{\sqrt{1+y'^2}}`$, $`y=Cx+\dfrac{C}{\sqrt{1+C^2}}`$.

$`y'=C`$, $`y-xy'=\dfrac{C}{\sqrt{1+C^2}}=\dfrac{y'}{\sqrt{1+y'^2}}`$.

**Respuesta:** sí, es solución (la familia de rectas es la solución general de esta ecuación de Clairaut).

## Variante 8

**Enunciado.** $`(1+xy)\,y'+y^2=0`$, $`x=te^{t}`$, $`y=e^{-t}`$.

$`x'_t=(1+t)e^{t}`$, $`y'_t=-e^{-t}`$, $`y'=\dfrac{y'_t}{x'_t}=-\dfrac{e^{-2t}}{1+t}`$; $`xy=t`$. Entonces $`(1+t)\cdot\Bigl(-\dfrac{e^{-2t}}{1+t}\Bigr)+e^{-2t}=0`$.

**Respuesta:** sí, es solución (para $`t\neq-1`$, donde $`x'_t\neq0`$).

## Variante 9

**Enunciado.** $`(xy+1)\,dx-(x^2+1)\,dy=0`$, $`y=x+C\sqrt{1+x^2}`$.

$`y'=1+\dfrac{Cx}{\sqrt{1+x^2}}`$, $`(x^2+1)y'=x^2+1+Cx\sqrt{1+x^2}`$, $`xy+1=x^2+Cx\sqrt{1+x^2}+1`$ son iguales.

**Respuesta:** sí, es solución en toda la recta.

## Variante 10

**Enunciado.** $`xy'-y=xe^{x}`$, $`y=x\Bigl(1+\displaystyle\int\frac{e^{x}}{x}\,dx\Bigr)`$.

Sea $`I(x)=\displaystyle\int\frac{e^x}{x}\,dx`$, $`I'=\dfrac{e^x}{x}`$. Entonces $`y'=1+I+x\cdot\dfrac{e^x}{x}=1+I+e^x`$, y $`xy'-y=x+xI+xe^x-x-xI=xe^x`$.

**Respuesta:** sí, es solución para $`x\neq0`$ (la integral no es elemental, es la integral exponencial $`\mathrm{Ei}\,x`$, pero la comprobación no la necesita).
