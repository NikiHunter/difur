---
id: filippov-06
type: filippov
status: checked-with-sympy
tags:
- filippov
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Filippov §6 — Ecuaciones exactas y factor integrante

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Filippov/Filippov §6 — Ecuaciones exactas y factor integrante.md`](<../../../diffeq/es/Filippov/Filippov §6 — Ecuaciones exactas y factor integrante.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/Филиппов/Филиппов §6 — Уравнения в полных дифференциалах.md>) · [EN](<../../en/Filippov/Filippov §6 — Exact equations and integrating factors.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — libro de problemas de A. F. Filippov**
>
> Problemas 193–212 del § 6 de «Problemas de ecuaciones diferenciales» de A. F. Filippov. Los pasos de las soluciones enlazan con la [teoría breve](<Filippov — teoría.md>); para cada respuesta sympy comprueba que $`\mu M=U'_x`$ y $`\mu N=U'_y`$ (`python3 scripts/check_solutions.py`).

Navegación: [índice](<Filippov — índice.md>) · [teoría](<Filippov — teoría.md>) · anterior: [§5](<Filippov §5 — Ecuaciones lineales de primer orden.md>)

**Los problemas 193–194** son [ecuaciones exactas](<Filippov — teoría.md#ecuaciones-exactas>).

## Problema 193

**Enunciado.** $`3x^2(1+\ln y)\,dx=\left(2y-\dfrac{x^3}{y}\right)dy`$.

**Solución.**
1. **La forma** $`M\,dx+N\,dy=0`$: $`M=3x^2(1+\ln y)`$, $`N=\dfrac{x^3}{y}-2y`$.
2. **Criterio** ([ecuación exacta](<Filippov — teoría.md#ecuaciones-exactas>)): $`M'_y=\dfrac{3x^2}{y}=N'_x`$: la ecuación es exacta.
3. **Hallamos $`U`$:** $`U=\displaystyle\int M\,dx=x^3(1+\ln y)+\varphi(y)`$; $`U'_y=\dfrac{x^3}{y}+\varphi'(y)=N`$, así que $`\varphi'=-2y`$, $`\varphi=-y^2`$.

**Respuesta:** $`x^3(1+\ln y)-y^2=C`$.

**Comprobación.** $`U'_x=3x^2(1+\ln y)=M`$, $`U'_y=\dfrac{x^3}{y}-2y=N`$. ✓

## Problema 194

**Enunciado.** $`\left(\dfrac{x}{\sin y}+2\right)dx+\dfrac{(x^2+1)\cos y}{\cos2y-1}\,dy=0`$.

**Solución.**
1. **Simplificamos:** $`\cos2y-1=-2\sin^2y`$, así que $`N=-\dfrac{(x^2+1)\cos y}{2\sin^2y}`$.
2. **Criterio:** $`M'_y=-\dfrac{x\cos y}{\sin^2y}`$, $`N'_x=-\dfrac{2x\cos y}{2\sin^2y}`$: son iguales.
3. **Hallamos $`U`$:** $`U=\dfrac{x^2}{2\sin y}+2x+\varphi(y)`$; $`U'_y=-\dfrac{x^2\cos y}{2\sin^2y}+\varphi'=N`$, así que $`\varphi'=-\dfrac{\cos y}{2\sin^2y}`$, $`\varphi=\dfrac{1}{2\sin y}`$.

**Respuesta:** $`\dfrac{x^2+1}{2\sin y}+2x=C`$.

**Comprobación.** $`U'_x=\dfrac{x}{\sin y}+2=M`$, $`U'_y=-\dfrac{(x^2+1)\cos y}{2\sin^2y}=N`$. ✓

**Resolver las ecuaciones 195–212 hallando de algún modo un [factor integrante](<Filippov — teoría.md#factor-integrante>) o mediante un cambio de variables.** Ayuda la [tabla de diferenciales exactas](<Filippov — teoría.md#tabla-de-diferenciales-exactas>).

## Problema 195

**Enunciado.** $`(x^2+y^2+x)\,dx+y\,dy=0`$.

**Solución.**
1. **Un factor $`\mu(x)`$:** $`\dfrac{M'_y-N'_x}{N}=\dfrac{2y-0}{y}=2`$ depende solo de $`x`$ (es constante), $`\dfrac{\mu'}{\mu}=2`$, $`\mu=e^{2x}`$.
2. **O agrupando:** $`(x^2+y^2)\,dx+\dfrac12\,d(x^2+y^2)=0`$; dividimos entre $`x^2+y^2`$: $`dx+\dfrac12\,d\ln(x^2+y^2)=0`$.
3. **Integramos:** $`x+\dfrac12\ln(x^2+y^2)=c`$, es decir, $`(x^2+y^2)e^{2x}=C`$.

**Respuesta:** $`(x^2+y^2)\,e^{2x}=C`$.

**Comprobación.** $`U=\dfrac{(x^2+y^2)e^{2x}}{2}`$: $`U'_x=e^{2x}(x^2+y^2+x)=\mu M`$, $`U'_y=ye^{2x}=\mu N`$. ✓

## Problema 196

**Enunciado.** $`(x^2+y^2+y)\,dx-x\,dy=0`$.

**Solución.**
1. **Agrupamos:** $`(x^2+y^2)\,dx+(y\,dx-x\,dy)=0`$.
2. **El factor** $`\mu=\dfrac{1}{x^2+y^2}`$: $`dx+\dfrac{y\,dx-x\,dy}{x^2+y^2}=0`$, y según la [tabla](<Filippov — teoría.md#tabla-de-diferenciales-exactas>) $`\dfrac{y\,dx-x\,dy}{x^2+y^2}=-d\left(\operatorname{arctg}\dfrac yx\right)`$.
3. **Integramos:** $`x-\operatorname{arctg}\dfrac yx=C`$, es decir, $`y=x\operatorname{tg}(x+C)`$.
4. **Soluciones perdidas:** $`x^2+y^2=0`$ es solo un punto; la recta $`x=0`$ es una curva integral ($`dx=0`$, $`-x\,dy=0`$).

**Respuesta:** $`y=x\operatorname{tg}(x+C)`$; $`x=0`$.

**Comprobación.** $`y'=\operatorname{tg}(x+C)+\dfrac{x}{\cos^2(x+C)}`$, $`xy'=y+x^2\left(1+\operatorname{tg}^2(x+C)\right)=y+x^2+y^2`$. ✓

## Problema 197

**Enunciado.** $`y\,dy=(x\,dy+y\,dx)\sqrt{1+y^2}`$.

**Solución.**
1. **Reconocemos diferenciales:** $`x\,dy+y\,dx=d(xy)`$, y $`\dfrac{y\,dy}{\sqrt{1+y^2}}=d\sqrt{1+y^2}`$.
2. **El factor** $`\mu=\dfrac{1}{\sqrt{1+y^2}}`$: $`d\sqrt{1+y^2}=d(xy)`$.
3. **Integramos:** $`\sqrt{1+y^2}=xy+C`$.

**Respuesta:** $`\sqrt{1+y^2}=xy+C`$.

**Comprobación.** $`d\left(\sqrt{1+y^2}-xy\right)=\dfrac{y\,dy}{\sqrt{1+y^2}}-x\,dy-y\,dx=\dfrac{y\,dy-(x\,dy+y\,dx)\sqrt{1+y^2}}{\sqrt{1+y^2}}=0`$. ✓

## Problema 198

**Enunciado.** $`xy^2(xy'+y)=1`$.

**Solución.**
1. **Cambio** $`u=xy`$: $`xy'+y=u'`$, $`xy^2=\dfrac{u^2}{x}`$, así que $`\dfrac{u^2u'}{x}=1`$.
2. **Separamos:** $`u^2\,du=x\,dx`$, $`\dfrac{u^3}{3}=\dfrac{x^2}{2}+c`$.
3. **El factor** $`\mu=x`$ da la misma respuesta: $`(x^2y^3-x)\,dx+x^3y^2\,dy=d\left(\dfrac{x^3y^3}{3}-\dfrac{x^2}{2}\right)`$.

**Respuesta:** $`2x^3y^3-3x^2=C`$.

**Comprobación.** Derivamos: $`6x^2y^2(y+xy')-6x=0`$, es decir, $`xy^2(xy'+y)=1`$. ✓ La misma ecuación: [prueba 1, variante 3, ejercicio 4](<../Pruebas/Prueba 1 — variante 3.md#ejercicio-4>).

## Problema 199

**Enunciado.** $`y^2\,dx-(xy+x^3)\,dy=0`$.

**Solución.**
1. **Agrupamos:** $`y\,(y\,dx-x\,dy)=x^3\,dy`$; según la tabla $`y\,dx-x\,dy=-x^2\,d\!\left(\dfrac yx\right)`$.
2. **Sustituimos:** $`-x^2y\,d\!\left(\dfrac yx\right)=x^3\,dy`$, es decir, $`-\dfrac yx\,d\!\left(\dfrac yx\right)=dy`$ (dividimos entre $`x^3`$).
3. **Integramos:** $`-\dfrac{y^2}{2x^2}=y+c`$, es decir, $`y^2+2x^2y=Cx^2`$. El factor correspondiente es $`\mu=\dfrac{1}{x^3}`$.
4. **Soluciones perdidas:** la recta $`x=0`$ es una curva integral; $`y=0`$ está incluida para $`C=0`$.

**Respuesta:** $`y^2+2x^2y=Cx^2`$; $`x=0`$.

**Comprobación.** $`U=-\dfrac{y^2}{2x^2}-y`$: $`U'_x=\dfrac{y^2}{x^3}=\mu M`$, $`U'_y=-\dfrac{y}{x^2}-1=-\dfrac{xy+x^3}{x^3}=\mu N`$. ✓

## Problema 200

**Enunciado.** $`\left(y-\dfrac1x\right)dx+\dfrac{dy}{y}=0`$.

**Solución.**
1. **Como ecuación diferencial:** $`y'=-y\left(y-\dfrac1x\right)=\dfrac yx-y^2`$: una [ecuación de Bernoulli](<Filippov — teoría.md#ecuación-de-bernoulli>), $`n=2`$.
2. **Cambio** $`z=\dfrac1y`$: $`z'+\dfrac zx=1`$; $`z=\dfrac Cx`$, $`C'=x`$, $`z=\dfrac x2+\dfrac Cx`$.
3. **Forma explícita:** $`y=\dfrac{2x}{x^2+C}`$. La solución $`y=0`$ no pertenece a la ecuación (en ella aparece $`\dfrac{dy}{y}`$).
4. **El factor integrante** a partir de la respuesta: $`\dfrac xy-\dfrac{x^2}{2}=C`$, de donde $`\mu=\dfrac xy`$.

**Respuesta:** $`y=\dfrac{2x}{x^2+C}`$.

**Comprobación.** $`\mu M=x-\dfrac1y=U'_x`$ y $`\mu N=\dfrac{x}{y^2}=U'_y`$ para $`U=\dfrac{x^2}{2}-\dfrac xy`$. ✓

## Problema 201

**Enunciado.** $`(x^2+3\ln y)\,y\,dx=x\,dy`$.

**Solución.**
1. **Cambio** $`z=\ln y`$, $`z'=\dfrac{y'}{y}`$: $`xz'=x^2+3z`$, es decir, $`z'-\dfrac{3z}{x}=x`$: lineal.
2. **Homogénea:** $`z=Cx^3`$; variación: $`C'x^3=x`$, $`C=-\dfrac1x+C_1`$; $`z=Cx^3-x^2`$.
3. **El factor:** de $`\dfrac{\ln y}{x^3}+\dfrac1x=C`$ se obtiene $`\mu=\dfrac{1}{x^4y}`$ (salvo el signo).

**Respuesta:** $`\ln y=Cx^3-x^2`$.

**Comprobación.** $`y=e^{Cx^3-x^2}`$: $`xy'=x(3Cx^2-2x)y=(3Cx^3-2x^2)y=(x^2+3\ln y)\,y`$. ✓

## Problema 202

**Enunciado.** $`y^2\,dx+(xy+\operatorname{tg}xy)\,dy=0`$.

**Solución.**
1. **Cambio** $`u=xy`$, $`du=x\,dy+y\,dx`$: $`y\,(y\,dx+x\,dy)+\operatorname{tg}u\,dy=0`$, es decir, $`y\,du+\operatorname{tg}u\,dy=0`$.
2. **Separamos:** $`\dfrac{du}{\operatorname{tg}u}=-\dfrac{dy}{y}`$, $`\ln|\sin u|=-\ln|y|+c`$, $`y\sin u=C`$.
3. **Soluciones perdidas:** $`\operatorname{tg}u=0`$, es decir, $`xy=\pi n`$, e $`y=0`$: incluidas para $`C=0`$. El factor es $`\mu=\cos xy`$.

**Respuesta:** $`y\sin xy=C`$.

**Comprobación.** $`U=y\sin xy`$: $`U'_x=y^2\cos xy=\mu M`$, $`U'_y=\sin xy+xy\cos xy=\cos xy\,(\operatorname{tg}xy+xy)=\mu N`$. ✓

## Problema 203

**Enunciado.** $`y(x+y)\,dx+(xy+1)\,dy=0`$.

**Solución.**
1. **Un factor $`\mu(y)`$:** $`M'_y=x+2y`$, $`N'_x=y`$, $`\dfrac{N'_x-M'_y}{M}=\dfrac{-(x+y)}{y(x+y)}=-\dfrac1y`$ depende solo de $`y`$; $`\dfrac{\mu'}{\mu}=-\dfrac1y`$, $`\mu=\dfrac1y`$.
2. **Ecuación exacta:** $`(x+y)\,dx+\left(x+\dfrac1y\right)dy=0`$; $`U=\dfrac{x^2}{2}+xy+\varphi(y)`$, $`U'_y=x+\varphi'=x+\dfrac1y`$, $`\varphi=\ln|y|`$.
3. **Soluciones perdidas:** multiplicamos por $`\dfrac1y`$; comprobamos $`y=0`$: $`dy=0`$ y $`M=0`$, es solución.

**Respuesta:** $`\dfrac{x^2}{2}+xy+\ln|y|=C`$; $`y=0`$.

**Comprobación.** $`U'_x=x+y=\mu M`$, $`U'_y=x+\dfrac1y=\mu N`$. ✓

## Problema 204

**Enunciado.** $`y(y^2+1)\,dx+x(y^2-x+1)\,dy=0`$.

**Solución.**
1. **Agrupamos:** $`(y^2+1)(y\,dx+x\,dy)-x^2\,dy=0`$, es decir, $`(y^2+1)\,d(xy)=x^2\,dy`$.
2. **El factor** $`\mu=\dfrac{1}{x^2y^2(y^2+1)}`$: $`\dfrac{d(xy)}{(xy)^2}=\dfrac{dy}{y^2(1+y^2)}=\left(\dfrac1{y^2}-\dfrac{1}{1+y^2}\right)dy`$.
3. **Integramos:** $`-\dfrac1{xy}=-\dfrac1y-\operatorname{arctg}y+c`$, es decir, $`\dfrac1y-\dfrac{1}{xy}+\operatorname{arctg}y=C`$.
4. **Soluciones perdidas:** $`x=0`$ ($`dx=0`$, $`N=0`$) e $`y=0`$ ($`dy=0`$, $`M=0`$) son soluciones.

**Respuesta:** $`\dfrac{x-1}{xy}+\operatorname{arctg}y=C`$; $`x=0`$; $`y=0`$.

**Comprobación.** $`U=\dfrac{x-1}{xy}+\operatorname{arctg}y`$: $`U'_x=\dfrac{1}{x^2y}=\mu M`$, $`U'_y=-\dfrac{x-1}{xy^2}+\dfrac{1}{1+y^2}=\mu N`$ (comprobado con sympy). ✓

## Problema 205

**Enunciado.** $`(x^2+2x+y)\,dx=(x-3x^2y)\,dy`$.

**Solución.**
1. **La forma:** $`M=x^2+2x+y`$, $`N=3x^2y-x`$; $`M'_y=1`$, $`N'_x=6xy-1`$.
2. **Un factor $`\mu(x)`$:** $`\dfrac{M'_y-N'_x}{N}=\dfrac{2-6xy}{x(3xy-1)}=-\dfrac2x`$, $`\mu=\dfrac{1}{x^2}`$.
3. **Ecuación exacta:** $`\left(1+\dfrac2x+\dfrac{y}{x^2}\right)dx+\left(3y-\dfrac1x\right)dy=0`$; $`U=x+2\ln|x|-\dfrac yx+\varphi(y)`$, $`\varphi'=3y`$, $`\varphi=\dfrac{3y^2}{2}`$.
4. **Soluciones perdidas:** la recta $`x=0`$ es solución ($`dx=0`$, $`N(0,y)=0`$).

**Respuesta:** $`x+2\ln|x|-\dfrac yx+\dfrac{3y^2}{2}=C`$; $`x=0`$.

**Comprobación.** $`U'_x=1+\dfrac2x+\dfrac{y}{x^2}=\mu M`$, $`U'_y=-\dfrac1x+3y=\mu N`$. ✓

## Problema 206

**Enunciado.** $`y\,dx-x\,dy=2x^3\operatorname{tg}\dfrac yx\,dx`$.

**Solución.**
1. **Reconocemos la diferencial:** $`y\,dx-x\,dy=-x^2\,d\!\left(\dfrac yx\right)`$, así que con $`u=\dfrac yx`$: $`-x^2\,du=2x^3\operatorname{tg}u\,dx`$.
2. **Separamos:** $`\dfrac{du}{\operatorname{tg}u}=-2x\,dx`$, $`\ln|\sin u|=-x^2+c`$, $`\sin u=Ce^{-x^2}`$.
3. **Soluciones perdidas:** $`\operatorname{tg}u=0`$ da las soluciones $`y=\pi nx`$, incluidas para $`C=0`$. El factor es $`\mu=-\dfrac{e^{x^2}\cos(y/x)}{x^2}`$.

**Respuesta:** $`\sin\dfrac yx=Ce^{-x^2}`$.

**Comprobación.** $`y=x\arcsin\left(Ce^{-x^2}\right)`$ se sustituye con sympy, y $`U=e^{x^2}\sin\dfrac yx`$ da $`U'_x=\mu M`$, $`U'_y=\mu N`$. ✓

## Problema 207

**Enunciado.** $`y^2\,dx+(e^x-y)\,dy=0`$.

**Solución.**
1. **La función $`x(y)`$:** $`\dfrac{dx}{dy}=\dfrac{y-e^x}{y^2}`$; cambio $`z=e^{-x}`$, $`z'=-e^{-x}x'`$: $`z'=\dfrac{1-yz}{y^2}`$, es decir, $`z'+\dfrac zy=\dfrac{1}{y^2}`$: lineal.
2. **Resolvemos:** $`z=\dfrac Cy`$, $`C'=\dfrac1y`$, $`C=\ln|y|+C_1`$; $`e^{-x}=\dfrac{\ln|y|+C}{y}`$.
3. **El factor:** de $`ye^{-x}-\ln|y|=C`$ se obtiene $`\mu=\dfrac{e^{-x}}{y}`$ (salvo el signo).
4. **Soluciones perdidas:** $`y=0`$ ($`dy=0`$, $`M=0`$) es solución.

**Respuesta:** $`ye^{-x}-\ln|y|=C`$; $`y=0`$.

**Comprobación.** $`U=\ln|y|-ye^{-x}`$: $`U'_x=ye^{-x}=\mu M`$, $`U'_y=\dfrac1y-e^{-x}=\dfrac{e^{-x}(e^x-y)}{y}=\mu N`$. ✓

## Problema 208

**Enunciado.** $`xy\,dx=(y^3+x^2y+x^2)\,dy`$.

**Solución.**
1. **Cambio** $`z=x^2`$, $`dz=2x\,dx`$: $`\dfrac{y}{2}\,dz=(y^3+zy+z)\,dy`$, es decir, $`z'_y-2\left(1+\dfrac1y\right)z=2y^2`$: lineal en $`z(y)`$.
2. **Homogénea:** $`\ln|z|=2y+2\ln|y|`$, $`z=Cy^2e^{2y}`$.
3. **Variación:** $`C'y^2e^{2y}=2y^2`$, $`C=-e^{-2y}+C_1`$; $`z=Cy^2e^{2y}-y^2`$.
4. **Soluciones perdidas:** $`y=0`$ ($`dy=0`$, $`M=0`$) es solución. El factor es $`\mu=\dfrac{e^{-2y}}{y^3}`$.

**Respuesta:** $`x^2=y^2\left(Ce^{2y}-1\right)`$; $`y=0`$.

**Comprobación.** $`U=\dfrac{(x^2+y^2)e^{-2y}}{2y^2}`$: $`U'_x=\dfrac{xe^{-2y}}{y^2}=\mu M`$, $`U'_y=-\dfrac{(y^3+x^2y+x^2)e^{-2y}}{y^3}=\mu N`$. ✓

## Problema 209

**Enunciado.** $`x^2y\,(y\,dx+x\,dy)=2y\,dx+x\,dy`$.

**Solución.**
1. **Reconocemos diferenciales:** $`y\,dx+x\,dy=d(xy)`$, y $`x(2y\,dx+x\,dy)=d(x^2y)`$.
2. **Multiplicamos por $`x`$:** $`x^3y\,d(xy)=d(x^2y)`$. Con $`u=xy`$, $`v=x^2y`$ se tiene $`x^3y=xv`$ y $`x=\dfrac vu`$, así que $`\dfrac{v^2}{u}\,du=dv`$.
3. **Separamos:** $`\dfrac{du}{u}=\dfrac{dv}{v^2}`$, $`\ln|u|=-\dfrac1v+C`$, es decir, $`\ln|xy|+\dfrac{1}{x^2y}=C`$.
4. **Soluciones perdidas:** $`u=0`$ o $`v=0`$: $`x=0`$ e $`y=0`$ son soluciones. El factor es $`\mu=\dfrac{1}{x^3y^2}`$.

**Respuesta:** $`\ln|xy|+\dfrac{1}{x^2y}=C`$; $`x=0`$; $`y=0`$.

**Comprobación.** $`U=\ln|xy|+\dfrac{1}{x^2y}`$: $`U'_x=\dfrac1x-\dfrac{2}{x^3y}=\mu\,(x^2y^2-2y)`$, $`U'_y=\dfrac1y-\dfrac{1}{x^2y^2}=\mu\,(x^3y-x)`$. ✓

## Problema 210

**Enunciado.** $`(x^2-y^2+y)\,dx+x(2y-1)\,dy=0`$.

**Solución.**
1. **Un factor $`\mu(x)`$:** $`M'_y=1-2y`$, $`N'_x=2y-1`$, $`\dfrac{M'_y-N'_x}{N}=\dfrac{2(1-2y)}{x(2y-1)}=-\dfrac2x`$, $`\mu=\dfrac1{x^2}`$.
2. **Ecuación exacta:** $`\left(1-\dfrac{y^2-y}{x^2}\right)dx+\dfrac{2y-1}{x}\,dy=0`$, $`U=x+\dfrac{y^2-y}{x}`$.
3. **Soluciones perdidas:** la recta $`x=0`$ es solución ($`dx=0`$, $`N(0,y)=0`$).

**Respuesta:** $`x^2+y^2-y=Cx`$; $`x=0`$.

**Comprobación.** $`U'_x=1-\dfrac{y^2-y}{x^2}=\mu M`$, $`U'_y=\dfrac{2y-1}{x}=\mu N`$. ✓

## Problema 211

**Enunciado.** $`(2x^2y^2+y)\,dx+(x^3y-x)\,dy=0`$.

**Solución.**
1. **Agrupamos:** $`xy\,(2xy\,dx+x^2\,dy)+(y\,dx-x\,dy)=0`$, es decir, $`xy\,d(x^2y)-x^2\,d\!\left(\dfrac yx\right)=0`$.
2. **Dividimos entre $`x^2`$:** $`\dfrac yx\,d(x^2y)-d\!\left(\dfrac yx\right)=0`$; con $`p=x^2y`$, $`q=\dfrac yx`$: $`q\,dp=dq`$, $`dp=\dfrac{dq}{q}`$.
3. **Integramos:** $`x^2y=\ln\left|\dfrac yx\right|+C`$. El factor es $`\mu=\dfrac{1}{xy}`$.
4. **Soluciones perdidas:** $`y=0`$ y $`x=0`$ son soluciones.

**Respuesta:** $`x^2y-\ln\left|\dfrac yx\right|=C`$; $`x=0`$; $`y=0`$.

**Comprobación.** $`U=x^2y-\ln\left|\dfrac yx\right|`$: $`U'_x=2xy+\dfrac1x=\dfrac{2x^2y^2+y}{xy}=\mu M`$, $`U'_y=x^2-\dfrac1y=\dfrac{x^3y-x}{xy}=\mu N`$. ✓

## Problema 212

**Enunciado.** $`(2x^2y^3-1)\,y\,dx+(4x^2y^3-1)\,x\,dy=0`$.

**Solución.**
1. **Un factor de la forma** $`\mu=x^\alpha y^\beta`$ ([factor integrante](<Filippov — teoría.md#factor-integrante>)): $`(\mu M)'_y=2(\beta+4)x^{\alpha+2}y^{\beta+3}-(\beta+1)x^\alpha y^\beta`$, $`(\mu N)'_x=4(\alpha+3)x^{\alpha+2}y^{\beta+3}-(\alpha+1)x^\alpha y^\beta`$.
2. **Igualamos los coeficientes:** $`2(\beta+4)=4(\alpha+3)`$ y $`\beta+1=\alpha+1`$, de donde $`\alpha=\beta=-2`$, $`\mu=\dfrac{1}{x^2y^2}`$.
3. **Ecuación exacta:** $`\left(2y^2-\dfrac{1}{x^2y}\right)dx+\left(4xy-\dfrac{1}{xy^2}\right)dy=0`$, $`U=2xy^2+\dfrac{1}{xy}`$.
4. **Soluciones perdidas:** $`x=0`$ e $`y=0`$ son soluciones.

**Respuesta:** $`2xy^2+\dfrac{1}{xy}=C`$; $`x=0`$; $`y=0`$.

**Comprobación.** $`U'_x=2y^2-\dfrac{1}{x^2y}=\mu M`$, $`U'_y=4xy-\dfrac{1}{xy^2}=\mu N`$. ✓
