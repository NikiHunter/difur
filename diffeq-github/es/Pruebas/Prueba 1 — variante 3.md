---
id: kr1-v3
type: test
status: checked-with-sympy
tags:
- test
- added-by-claude
- ode/first-order
added_by: claude
---
# Prueba 1 — variante 3

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Pruebas/Prueba 1 — variante 3.md`](<../../../diffeq/es/Pruebas/Prueba 1 — variante 3.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/Контрольные/КР1 — вариант 3.md>) · [EN](<../../en/Tests/Test 1 — variant 3.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> La tercera variante de la prueba 1 (5 ejercicios de 4 puntos; la escala está en la [versión de demostración](<Prueba 1 — versión de demostración.md>)). Cada respuesta está comprobada con sympy sustituyéndola en la ecuación (`python3 scripts/check_solutions.py`). Las figuras siguen las mismas convenciones que en la versión de demostración.

Véase también: [Prueba 1 — preparación para la recuperación](<Prueba 1 — preparación para la recuperación.md>), [Tareas — índice](<../Tareas/Tareas — índice.md>).

## Ejercicio 1

**Enunciado.** Resuelva el problema de Cauchy $`(x+2y)\,y'=1`$, $`y(0)=-1`$.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Ecuación lineal de primer orden, Resolución de la ecuación lineal de primer orden.

**Solución.**
1. Respecto de $`y(x)`$ la ecuación no es lineal, pero si se toma $`x`$ como función de $`y`$, entonces $`\dfrac{dx}{dy}=\dfrac{1}{y'}=x+2y`$ es la ecuación lineal $`x'-x=2y`$.
2. Homogénea: $`x'=x`$, $`x=Ce^{y}`$.
3. Variación de la constante: $`C'(y)e^{y}=2y`$, $`C'=2ye^{-y}`$, $`C=-2(y+1)e^{-y}+C_1`$ (por partes).
4. La solución general: $`x=C_1e^{y}-2y-2`$.
5. La condición inicial: el punto $`x=0`$, $`y=-1`$: $`0=C_1e^{-1}+2-2`$, de donde $`C_1=0`$.
6. $`x=-2y-2`$, es decir, $`y=-\dfrac x2-1`$.

**Respuesta:** $`y=-\dfrac x2-1`$ (la solución general de la ecuación es $`x=Ce^{y}-2y-2`$).

**Comprobación.** $`y'=-\dfrac12`$, $`x+2y=x-x-2=-2`$, $`(x+2y)y'=(-2)\cdot\bigl(-\tfrac12\bigr)=1`$. ✓ $`y(0)=-1`$. ✓

> [!WARNING]
> **Qué hay que vigilar**
>
> - Si $`y'`$ aparece sola y $`x`$ entra linealmente, se pasa a $`x(y)`$: $`\dfrac{dx}{dy}=\dfrac1{y'}`$.
> - La condición $`y(0)=-1`$ significa $`x=0`$ para $`y=-1`$; hay que sustituirla así en $`x=x(y)`$.
> - La respuesta de un problema de Cauchy es una sola curva, sin constante arbitraria.

![isoclines-kr1-v3-1.png](../../../diffeq/Источники/Рисунки/isoclines-kr1-v3-1.png)

Las isoclinas $`x+2y=\dfrac1k`$ son rectas paralelas de pendiente $`-\dfrac12`$. La solución del problema de Cauchy (el punto $`(0,-1)`$) es a su vez la isoclina $`k=-\dfrac12`$: su pendiente es $`k`$.

## Ejercicio 2

**Enunciado.** Resuelva la ecuación $`(y^2-2xy)\,dx+x^2\,dy=0`$.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Práctica 03 — Ecuaciones homogéneas (este tema no está en las clases).

**Solución.**
1. $`y'=\dfrac{2xy-y^2}{x^2}=2\dfrac yx-\Bigl(\dfrac yx\Bigr)^2`$ es una ecuación homogénea. Cambio $`y=ux`$: $`u+xu'=2u-u^2`$, es decir, $`xu'=u-u^2`$.
2. $`u=0`$ y $`u=1`$ anulan el segundo miembro: son las soluciones $`y=0`$ y $`y=x`$.
3. Si no, separamos: $`\dfrac{du}{u(1-u)}=\dfrac{dx}{x}`$; como $`\dfrac{1}{u(1-u)}=\dfrac1u+\dfrac{1}{1-u}`$, obtenemos $`\ln\Bigl|\dfrac{u}{1-u}\Bigr|=\ln|x|+c`$, es decir, $`\dfrac{u}{1-u}=Cx`$.
4. $`u=\dfrac{Cx}{1+Cx}`$, $`y=\dfrac{Cx^2}{1+Cx}=\dfrac{x^2}{x+C_1}`$, donde $`C_1=\dfrac1C`$.
5. Comprobamos las perdidas: $`y=x`$ queda incluida con $`C_1=0`$; $`y=0`$ no está en la fórmula: se escribe aparte. En la forma simétrica también $`x=0`$ es solución ($`dx=0`$, $`x^2dy=0`$).

**Respuesta:** $`y=\dfrac{x^2}{x+C}`$; $`y=0`$; y también $`x=0`$.

**Comprobación.** $`y'=\dfrac{2x(x+C)-x^2}{(x+C)^2}=\dfrac{x^2+2Cx}{(x+C)^2}`$; $`y^2-2xy=\dfrac{x^4-2x^3(x+C)}{(x+C)^2}=-\dfrac{x^4+2Cx^3}{(x+C)^2}=-x^2y'`$. ✓

> [!WARNING]
> **Qué hay que vigilar**
>
> - Las raíces del segundo miembro $`u-u^2=0`$ son soluciones perdidas; hay que comprobar cada una: ¿está en la fórmula general para algún $`C`$?
> - La misma ecuación es la ecuación de Bernoulli $`y'-\dfrac2xy=-\dfrac{y^2}{x^2}`$; el cambio $`z=\dfrac1y`$ da la misma respuesta.

![isoclines-kr1-v3-2.png](../../../diffeq/Источники/Рисунки/isoclines-kr1-v3-2.png)

Discontinuas: las rectas integrales $`y=0`$, $`y=x`$ (que son también las isoclinas $`k=0`$ y $`k=1`$) y $`x=0`$.

## Ejercicio 3

**Enunciado.** Resuelva la ecuación $`(2x+y)\,dy=x\,dx-4\ln y\,dy`$.

> [!WARNING]
> **Probable errata en el enunciado**
>
> Escrita así, $`x\,\dfrac{dx}{dy}=2x+y+4\ln y`$ es una ecuación de Abel de segunda especie: no es lineal, ni homogénea, ni de variables separables, ni exacta (sympy tampoco encuentra para ella un método estándar). En el tema «ecuaciones lineales» esta ecuación aparece con $`y\,dx`$: $`(2x+y)\,dy=y\,dx-4\ln y\,dy`$, y entonces es lineal respecto de $`x(y)`$. Abajo se resuelve esa versión; conviene cotejar el enunciado con el original.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Ecuación lineal de primer orden, Resolución de la ecuación lineal de primer orden.

**Solución** (para $`y\,dx=(2x+y+4\ln y)\,dy`$, $`y>0`$).
1. Tomamos $`x=x(y)`$ como incógnita: $`\dfrac{dx}{dy}=\dfrac{2x}{y}+1+\dfrac{4\ln y}{y}`$ es lineal respecto de $`x`$.
2. Homogénea: $`\dfrac{dx}{x}=\dfrac{2\,dy}{y}`$, $`x=Cy^2`$.
3. Variación: $`C'y^2=1+\dfrac{4\ln y}{y}`$, $`C'=\dfrac{1}{y^2}+\dfrac{4\ln y}{y^3}`$.
4. Por partes ($`u=\ln y`$, $`dv=4y^{-3}dy`$, $`v=-2y^{-2}`$): $`\displaystyle\int\frac{4\ln y}{y^3}\,dy=-\frac{2\ln y}{y^2}+\int\frac{2}{y^3}\,dy=-\frac{2\ln y}{y^2}-\frac{1}{y^2}`$. Así, $`C=-\dfrac1y-\dfrac{2\ln y}{y^2}-\dfrac1{y^2}+C_1`$.
5. $`x=C_1y^2-y-2\ln y-1`$.

**Respuesta:** $`x=Cy^2-y-2\ln y-1`$.

**Comprobación.** $`\dfrac{dx}{dy}=2Cy-1-\dfrac2y`$; $`\dfrac{2x}{y}+1+\dfrac{4\ln y}{y}=2Cy-2-\dfrac{4\ln y}{y}-\dfrac2y+1+\dfrac{4\ln y}{y}=2Cy-1-\dfrac2y`$. ✓

![isoclines-kr1-v3-3.png](../../../diffeq/Источники/Рисунки/isoclines-kr1-v3-3.png)

La figura es para la ecuación $`y\,dx=(2x+y+4\ln y)\,dy`$: las curvas integrales $`x=Cy^2-y-2\ln y-1`$ (las curvas de nivel $`\dfrac{x+y+2\ln y+1}{y^2}=C`$).

## Ejercicio 4

**Enunciado.** Resuelva la ecuación $`xy^2\,(xy'+y)=1`$.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Factor integrante, Método del factor integrante, Ecuación exacta.

**Solución.**
1. Quitamos los paréntesis: $`x^2y^2y'+xy^3=1`$, es decir, $`(xy^3-1)\,dx+x^2y^2\,dy=0`$. $`M'_y=3xy^2\neq N'_x=2xy^2`$: no es exacta.
2. $`\dfrac{M'_y-N'_x}{N}=\dfrac{xy^2}{x^2y^2}=\dfrac1x`$ solo depende de $`x`$, así que hay un factor $`\mu(x)`$: $`\dfrac{\mu'}{\mu}=\dfrac1x`$, $`\mu=x`$.
3. $`(x^2y^3-x)\,dx+x^3y^2\,dy=0`$: ahora $`M'_y=3x^2y^2=N'_x`$.
4. $`u=\displaystyle\int x^3y^2\,dy=\frac{x^3y^3}{3}+\varphi(x)`$; $`u'_x=x^2y^3+\varphi'(x)=x^2y^3-x`$, $`\varphi=-\dfrac{x^2}{2}`$.
5. $`\dfrac{x^3y^3}{3}-\dfrac{x^2}{2}=C`$. Multiplicar por $`\mu=x`$ podría añadir la solución espuria $`x=0`$, pero no cumple la ecuación original ($`0\neq1`$).

Más corto: $`xy'+y=(xy)'`$, y el cambio $`z=xy`$ da $`\dfrac{z^2}{x}\,z'=1`$, $`z^2dz=x\,dx`$, $`\dfrac{z^3}{3}=\dfrac{x^2}{2}+C`$, la misma respuesta.

**Respuesta:** $`2x^3y^3-3x^2=C`$.

**Comprobación.** Derivamos $`2x^3y^3-3x^2=C`$: $`6x^2y^3+6x^3y^2y'-6x=0\iff x^2y^2y'+xy^3=1\iff xy^2(xy'+y)=1`$. ✓

> [!WARNING]
> **Qué hay que vigilar**
>
> - $`\mu(x)`$ se busca con $`\dfrac{M'_y-N'_x}{N}`$, y $`\mu(y)`$ con $`\dfrac{N'_x-M'_y}{M}`$; es fácil confundir signos y denominadores.
> - Tras multiplicar por $`\mu`$, volver a comprobar el criterio $`M'_y=N'_x`$.
> - Comprobar aparte los ceros de $`\mu`$ y los puntos donde $`\mu`$ no está definido: ahí pueden aparecer o perderse soluciones.

![isoclines-kr1-v3-4.png](../../../diffeq/Источники/Рисунки/isoclines-kr1-v3-4.png)

Las curvas integrales son las curvas de nivel $`2x^3y^3-3x^2=C`$; la isoclina $`k=0`$ es la curva $`xy^3=1`$.

## Ejercicio 5

**Enunciado.** Resuelva la ecuación $`2y'^2\,(y-xy')=1`$.

**Solución.**
1. $`y'=p`$: $`y-xp=\dfrac{1}{2p^2}`$, es decir, $`y=xp+\dfrac{1}{2p^2}`$, una ecuación de Clairaut $`y=xp+\psi(p)`$.
2. Derivamos respecto de $`x`$: $`p=p+xp'-\dfrac{p'}{p^3}`$, es decir, $`p'\Bigl(x-\dfrac{1}{p^3}\Bigr)=0`$.
3. $`p'=0`$: $`p=C`$, y la solución general es la familia de rectas $`y=Cx+\dfrac{1}{2C^2}`$.
4. $`x=\dfrac1{p^3}`$: $`p=x^{-1/3}`$, $`y=x\cdot x^{-1/3}+\dfrac{x^{2/3}}{2}=\dfrac32x^{2/3}`$ es la envolvente de la familia, la solución singular.

**Respuesta:** $`y=Cx+\dfrac{1}{2C^2}`$; la solución singular $`y=\dfrac32\sqrt[3]{x^2}`$ (es decir, $`8y^3=27x^2`$).

**Comprobación.** Las rectas: $`y'=C`$, $`y-xy'=\dfrac{1}{2C^2}`$, $`2C^2\cdot\dfrac{1}{2C^2}=1`$. ✓ Singular: $`y'=x^{-1/3}`$, $`y-xy'=\dfrac32x^{2/3}-x^{2/3}=\dfrac12x^{2/3}`$, $`2x^{-2/3}\cdot\dfrac12x^{2/3}=1`$. ✓

> [!WARNING]
> **Qué hay que vigilar**
>
> - En una ecuación de Clairaut la solución general se obtiene sustituyendo $`p\to C`$, sin integrar.
> - La solución singular (la envolvente) es obligatoria: sin ella la solución está incompleta. Se obtiene de $`x+\psi'(p)=0`$ junto con la propia ecuación.
