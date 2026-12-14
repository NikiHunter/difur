---
id: idz-06
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Tarea 06 — Factor integrante

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 06 — Factor integrante.md`](<../../../diffeq/es/Tareas/Tarea 06 — Factor integrante.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 06 — Интегрирующий множитель.md>) · [EN](<../../en/Assignments/Assignment 06 — Integrating factor.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 6 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy (`python3 scripts/check_solutions.py`): $`u'_x=\mu M`$, $`u'_y=\mu N`$. La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva las ecuaciones por el método del factor integrante o agrupando términos en diferenciales y haciendo un cambio de variable.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Factor integrante, Método del factor integrante, Teorema de existencia de un factor integrante. Esquema: si $`\dfrac{M'_y-N'_x}{N}=h(x)`$, entonces $`\mu=e^{\int h(x)\,dx}`$; si $`\dfrac{N'_x-M'_y}{M}=h(y)`$, entonces $`\mu=e^{\int h(y)\,dy}`$. Tras multiplicar por $`\mu`$ se resuelve la ecuación exacta. Hay que comprobar aparte las líneas donde $`\mu=0`$ o donde $`\mu`$ no está definido: ahí pueden aparecer o perderse soluciones.

## Variante 1

**Enunciado.** $`(1-x^2y)\,dx+x^2(y-x)\,dy=0`$.

**Solución.** $`M'_y=-x^2`$, $`N'_x=2xy-3x^2`$; $`\dfrac{M'_y-N'_x}{N}=\dfrac{2x^2-2xy}{x^2(y-x)}=-\dfrac2x`$, $`\mu=\dfrac1{x^2}`$. La ecuación $`\Bigl(\dfrac1{x^2}-y\Bigr)dx+(y-x)\,dy=0`$: $`u=-\dfrac1x-xy+\varphi(y)`$, $`u'_y=-x+\varphi'=y-x`$, $`\varphi=\dfrac{y^2}{2}`$. Para $`x=0`$ el factor no está definido, y $`x=0`$ es solución ($`dx=0`$, $`N=0`$).

**Respuesta:** $`\dfrac{y^2}{2}-xy-\dfrac1x=C`$; $`x=0`$.

**Comprobación.** $`u'_x=\dfrac1{x^2}-y=\dfrac{1-x^2y}{x^2}=\mu M`$, $`u'_y=y-x=\mu N`$. ✓

## Variante 2

**Enunciado.** $`(x^2+y)\,dx-x\,dy=0`$.

**Solución.** $`M'_y=1`$, $`N'_x=-1`$; $`\dfrac{M'_y-N'_x}{N}=-\dfrac2x`$, $`\mu=\dfrac1{x^2}`$. $`\Bigl(1+\dfrac{y}{x^2}\Bigr)dx-\dfrac{dy}{x}=0`$, $`u=x-\dfrac yx`$. La recta $`x=0`$ es solución.

**Respuesta:** $`x-\dfrac yx=C`$, es decir, $`y=x^2-Cx`$; $`x=0`$.

**Comprobación.** $`u'_x=1+\dfrac{y}{x^2}=\mu M`$, $`u'_y=-\dfrac1x=\mu N`$. ✓ Explícitamente: $`y'=2x-C`$, $`x^2+y-xy'=x^2+x^2-Cx-2x^2+Cx=0`$. ✓

## Variante 3

**Enunciado.** $`(x+y^2)\,dx-2xy\,dy=0`$.

**Solución.** $`M'_y=2y`$, $`N'_x=-2y`$; $`\dfrac{M'_y-N'_x}{N}=\dfrac{4y}{-2xy}=-\dfrac2x`$, $`\mu=\dfrac1{x^2}`$. $`\Bigl(\dfrac1x+\dfrac{y^2}{x^2}\Bigr)dx-\dfrac{2y}{x}\,dy=0`$, $`u=\ln|x|-\dfrac{y^2}{x}`$. La recta $`x=0`$ es solución.

**Respuesta:** $`\ln|x|-\dfrac{y^2}{x}=C`$, es decir, $`y^2=x\bigl(\ln|x|-C\bigr)`$; $`x=0`$.

**Comprobación.** $`u'_x=\dfrac1x+\dfrac{y^2}{x^2}=\mu M`$, $`u'_y=-\dfrac{2y}{x}=\mu N`$. ✓

## Variante 4

**Enunciado.** $`(2x^2y+2y+5)\,dx+(2x^3+2x)\,dy=0`$.

**Solución.** $`M'_y=2x^2+2`$, $`N'_x=6x^2+2`$; $`\dfrac{M'_y-N'_x}{N}=\dfrac{-4x^2}{2x(x^2+1)}=-\dfrac{2x}{x^2+1}`$, $`\mu=\dfrac{1}{x^2+1}`$. $`\Bigl(2y+\dfrac{5}{x^2+1}\Bigr)dx+2x\,dy=0`$, $`u=2xy+5\operatorname{arctg}x`$. El factor no se anula nunca, así que no se pierde nada.

**Respuesta:** $`2xy+5\operatorname{arctg}x=C`$.

**Comprobación.** $`u'_x=2y+\dfrac{5}{1+x^2}=\dfrac{2x^2y+2y+5}{x^2+1}=\mu M`$, $`u'_y=2x=\dfrac{2x^3+2x}{x^2+1}=\mu N`$. ✓

## Variante 5

**Enunciado.** $`(x^4\ln x-2xy^3)\,dx+3x^2y^2\,dy=0`$.

**Solución.** $`M'_y=-6xy^2`$, $`N'_x=6xy^2`$; $`\dfrac{M'_y-N'_x}{N}=\dfrac{-12xy^2}{3x^2y^2}=-\dfrac4x`$, $`\mu=\dfrac1{x^4}`$. $`\Bigl(\ln x-\dfrac{2y^3}{x^3}\Bigr)dx+\dfrac{3y^2}{x^2}\,dy=0`$, $`u=x\ln x-x+\dfrac{y^3}{x^2}`$ ($`x>0`$ por $`\ln x`$, así que $`x=0`$ no se considera).

**Respuesta:** $`\dfrac{y^3}{x^2}+x\ln x-x=C`$.

**Comprobación.** $`u'_x=\ln x+1-1-\dfrac{2y^3}{x^3}=\mu M`$, $`u'_y=\dfrac{3y^2}{x^2}=\mu N`$. ✓

## Variante 6

**Enunciado.** $`(x+\sin x+\sin y)\,dx+\cos y\,dy=0`$.

**Solución.** $`M'_y=\cos y`$, $`N'_x=0`$; $`\dfrac{M'_y-N'_x}{N}=1`$, $`\mu=e^{x}`$. $`u=e^{x}\sin y+\varphi(x)`$, $`u'_x=e^{x}\sin y+\varphi'=e^{x}(x+\sin x+\sin y)`$, $`\varphi'=e^{x}(x+\sin x)`$, $`\varphi=(x-1)e^{x}+\dfrac{e^{x}(\sin x-\cos x)}{2}`$. (Otra forma: $`\cos y\,dy=d(\sin y)`$, y el cambio $`z=\sin y`$ da la ecuación lineal $`z'+z=-x-\sin x`$.)

**Respuesta:** $`e^{x}\Bigl(\sin y+x-1+\dfrac{\sin x-\cos x}{2}\Bigr)=C`$.

**Comprobación.** $`u'_x=e^{x}\Bigl(\sin y+x-1+\dfrac{\sin x-\cos x}2\Bigr)+e^{x}\Bigl(1+\dfrac{\cos x+\sin x}2\Bigr)=e^{x}(\sin y+x+\sin x)=\mu M`$, $`u'_y=e^{x}\cos y=\mu N`$. ✓

## Variante 7

**Enunciado.** $`(2xy^2-3y^3)\,dx+(7-3xy^2)\,dy=0`$.

**Solución.** $`M'_y=4xy-9y^2`$, $`N'_x=-3y^2`$; $`\dfrac{N'_x-M'_y}{M}=\dfrac{6y^2-4xy}{y^2(2x-3y)}=-\dfrac2y`$, $`\mu=\dfrac1{y^2}`$. $`(2x-3y)\,dx+\Bigl(\dfrac7{y^2}-3x\Bigr)dy=0`$, $`u=x^2-3xy-\dfrac7y`$. Para $`y=0`$ el factor no está definido, y $`y=0`$ es solución ($`dy=0`$, $`M=0`$).

**Respuesta:** $`x^2-3xy-\dfrac7y=C`$; $`y=0`$.

**Comprobación.** $`u'_x=2x-3y=\mu M`$, $`u'_y=-3x+\dfrac7{y^2}=\mu N`$. ✓

## Variante 8

**Enunciado.** $`(3y^2-x)\,dx+(2y^3-6xy)\,dy=0`$.

**Solución.**
1. No hay factores de la forma $`\mu(x)`$, $`\mu(y)`$. Cambio de variable: $`(2y^3-6xy)\,dy=(y^2-3x)\cdot2y\,dy`$, y $`2y\,dy=d(y^2)`$. Con $`z=y^2`$: $`(3z-x)\,dx+(z-3x)\,dz=0`$, una ecuación homogénea.
2. $`\dfrac{dz}{dx}=\dfrac{x-3z}{z-3x}`$; $`z=vx`$: $`xv'=\dfrac{1-v^2}{v-3}`$, $`\dfrac{(v-3)\,dv}{1-v^2}=\dfrac{dx}{x}`$. Como $`\dfrac{v-3}{1-v^2}=\dfrac1{v-1}-\dfrac2{v+1}`$: $`\ln|v-1|-2\ln|v+1|=\ln|x|+c`$, $`\dfrac{v-1}{(v+1)^2}=Cx`$, es decir, $`z-x=C(z+x)^2`$.
3. Raíces de $`1-v^2=0`$: $`z=\pm x`$. La recta $`z=x`$ ($`y^2=x`$) queda incluida con $`C=0`$; $`z=-x`$ ($`y^2=-x`$) es una solución aparte.
4. El factor integrante de la ecuación homogénea es $`\mu=\dfrac{1}{xM+zN}=\dfrac{1}{z^2-x^2}`$, es decir, $`\mu=\dfrac{1}{y^4-x^2}`$, y la integral es $`u=2\ln|y^2+x|-\ln|y^2-x|`$.

**Respuesta:** $`y^2-x=C(y^2+x)^2`$; $`y^2=-x`$.

**Comprobación.** $`u'_x=\dfrac{2}{y^2+x}+\dfrac{1}{y^2-x}=\dfrac{3y^2-x}{y^4-x^2}=\mu M`$, $`u'_y=\dfrac{4y}{y^2+x}-\dfrac{2y}{y^2-x}=\dfrac{2y^3-6xy}{y^4-x^2}=\mu N`$. ✓ $`y^2=-x`$: $`2y\,dy=-dx`$, $`(3y^2-x)\,dx+(y^2-3x)\cdot(-dx)=(-4x+4x)\,dx=0`$. ✓

## Variante 9

**Enunciado.** $`(x^2+y^2+1)\,dx-2xy\,dy=0`$.

**Solución.** $`M'_y=2y`$, $`N'_x=-2y`$; $`\dfrac{M'_y-N'_x}{N}=-\dfrac2x`$, $`\mu=\dfrac1{x^2}`$. $`\Bigl(1+\dfrac{y^2+1}{x^2}\Bigr)dx-\dfrac{2y}{x}\,dy=0`$, $`u=x-\dfrac{y^2+1}{x}`$. La recta $`x=0`$ es solución ($`dx=0`$, $`N=0`$).

**Respuesta:** $`x-\dfrac{y^2+1}{x}=C`$, es decir, $`y^2=x^2-Cx-1`$; $`x=0`$.

**Comprobación.** $`u'_x=1+\dfrac{y^2+1}{x^2}=\mu M`$, $`u'_y=-\dfrac{2y}{x}=\mu N`$. ✓

## Variante 10

**Enunciado.** $`x\,dx+y\,dy+x(x\,dy-y\,dx)=0`$.

**Solución.** Agrupando en diferenciales: en coordenadas polares $`x\,dx+y\,dy=r\,dr`$, $`x\,dy-y\,dx=r^2\,d\varphi`$, $`x=r\cos\varphi`$. La ecuación: $`r\,dr+r^3\cos\varphi\,d\varphi=0`$, y para $`r\neq0`$: $`\dfrac{dr}{r^2}+\cos\varphi\,d\varphi=0`$, $`-\dfrac1r+\sin\varphi=C`$. Como $`\sin\varphi=\dfrac yr`$: $`\dfrac{y-1}{r}=C`$. (El factor integrante es $`\mu=(x^2+y^2)^{-3/2}`$.)

**Respuesta:** $`\dfrac{1-y}{\sqrt{x^2+y^2}}=C`$.

**Comprobación.** Para $`u=\dfrac{1-y}{r}`$, $`r=\sqrt{x^2+y^2}`$: $`du=-\dfrac{r^2\,dy+(1-y)(x\,dx+y\,dy)}{r^3}=-\dfrac{x\,dx+y\,dy+x^2\,dy-xy\,dx}{r^3}=-\dfrac{x\,dx+y\,dy+x(x\,dy-y\,dx)}{r^3}=0`$. ✓
