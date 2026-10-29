---
id: filippov-02
type: filippov
status: checked-with-sympy
tags:
- filippov
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Filippov §2 — Ecuaciones de variables separables

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Filippov/Filippov §2 — Ecuaciones de variables separables.md`](<../../../diffeq/es/Filippov/Filippov §2 — Ecuaciones de variables separables.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/Филиппов/Филиппов §2 — Уравнения с разделяющимися переменными.md>) · [EN](<../../en/Filippov/Filippov §2 — Separable equations.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — libro de problemas de A. F. Filippov**
>
> Problemas 51–68 del § 2 de «Problemas de ecuaciones diferenciales» de A. F. Filippov. Los pasos de las soluciones enlazan con la [teoría breve](<Filippov — teoría.md>); cada respuesta está comprobada con sympy sustituyéndola en la ecuación (`python3 scripts/check_solutions.py`).

Navegación: [índice](<Filippov — índice.md>) · [teoría](<Filippov — teoría.md>) · anterior: [§1](<Filippov §1 — Isoclinas.md>) · siguiente: [§4](<Filippov §4 — Ecuaciones homogéneas.md>)

**Resolver las ecuaciones 51–65.** El método principal es la [separación de variables](<Filippov — teoría.md#ecuaciones-de-variables-separables>); después siempre buscamos [soluciones perdidas](<Filippov — teoría.md#soluciones-perdidas-y-singulares>).

## Problema 51

**Enunciado.** $`xy\,dx+(x+1)\,dy=0`$.

**Solución.**
1. **Tipo.** Los coeficientes son productos de una función de $`x`$ y una de $`y`$: [ecuación de variables separables](<Filippov — teoría.md#ecuaciones-de-variables-separables>).
2. **Separamos** dividiendo entre $`y(x+1)`$: $`\dfrac{x\,dx}{x+1}+\dfrac{dy}{y}=0`$.
3. **Integramos.** Como $`\dfrac{x}{x+1}=1-\dfrac1{x+1}`$, resulta $`x-\ln|x+1|+\ln|y|=c`$, $`\ln|y|=\ln|x+1|-x+c`$, $`y=C(x+1)e^{-x}`$.
4. **Soluciones perdidas** ([comprobación](<Filippov — teoría.md#soluciones-perdidas-y-singulares>)): $`y=0`$ está incluida para $`C=0`$; la recta $`x=-1`$ es una curva integral ($`dx=0`$ y $`(x+1)\,dy=0`$) que la fórmula no contiene.

**Respuesta:** $`y=C(x+1)e^{-x}`$; $`x=-1`$.

**Comprobación.** $`y'=Ce^{-x}-C(x+1)e^{-x}=-Cxe^{-x}`$; $`xy+(x+1)y'=Cx(x+1)e^{-x}-Cx(x+1)e^{-x}=0`$. ✓

## Problema 52

**Enunciado.** $`\sqrt{y^2+1}\,dx=xy\,dy`$.

**Solución.**
1. **Separamos** dividiendo entre $`x\sqrt{y^2+1}`$: $`\dfrac{dx}{x}=\dfrac{y\,dy}{\sqrt{y^2+1}}`$.
2. **Integramos:** $`\ln|x|=\sqrt{y^2+1}+C`$.
3. **Soluciones perdidas:** $`\sqrt{y^2+1}\neq0`$; la recta $`x=0`$ es solución ($`dx=0`$, $`xy\,dy=0`$).

**Respuesta:** $`\ln|x|=\sqrt{y^2+1}+C`$; $`x=0`$.

**Comprobación.** $`d\left(\ln|x|-\sqrt{y^2+1}\right)=\dfrac{dx}{x}-\dfrac{y\,dy}{\sqrt{y^2+1}}=\dfrac{\sqrt{y^2+1}\,dx-xy\,dy}{x\sqrt{y^2+1}}=0`$ en virtud de la ecuación. ✓

## Problema 53

**Enunciado.** $`(x^2-1)\,y'+2xy^2=0`$; $`y(0)=1`$.

**Solución.**
1. **Separamos** dividiendo entre $`y^2(x^2-1)`$: $`\dfrac{dy}{y^2}=-\dfrac{2x\,dx}{x^2-1}`$.
2. **Integramos:** $`-\dfrac1y=-\ln|x^2-1|+c`$, es decir, $`\dfrac1y=\ln|x^2-1|+C`$.
3. **Condición inicial:** en $`x=0`$ tenemos $`1=\ln1+C`$, $`C=1`$. Cerca de $`x=0`$, $`|x^2-1|=1-x^2`$.
4. **La solución perdida** $`y=0`$ no pasa por el punto $`(0,1)`$.
5. **Intervalo:** la solución existe mientras $`1+\ln(1-x^2)>0`$, es decir, para $`|x|<\sqrt{1-e^{-1}}`$.

**Respuesta:** $`y=\dfrac{1}{1+\ln(1-x^2)}`$, $`|x|<\sqrt{1-e^{-1}}`$.

**Comprobación.** $`y'=\dfrac{2x}{(1-x^2)\bigl(1+\ln(1-x^2)\bigr)^2}=\dfrac{2xy^2}{1-x^2}`$, luego $`(x^2-1)y'+2xy^2=-2xy^2+2xy^2=0`$; $`y(0)=1`$. ✓

## Problema 54

**Enunciado.** $`y'\operatorname{ctg}x+y=2`$; $`y(x)\to-1`$ cuando $`x\to0`$.

**Solución.**
1. **Separamos:** $`y'\operatorname{ctg}x=2-y`$, $`\dfrac{dy}{2-y}=\operatorname{tg}x\,dx`$.
2. **Integramos:** $`-\ln|2-y|=-\ln|\cos x|+c`$, $`2-y=C\cos x`$, $`y=2-C\cos x`$; la solución $`y=2`$ está incluida para $`C=0`$.
3. **Condición sobre el límite** ([condiciones dadas por límites](<Filippov — teoría.md#condiciones-dadas-por-límites-o-acotación>)): $`y\to2-C`$ cuando $`x\to0`$, y $`2-C=-1`$ da $`C=3`$.

**Respuesta:** $`y=2-3\cos x`$.

**Comprobación.** $`y'=3\sin x`$, $`y'\operatorname{ctg}x+y=3\cos x+2-3\cos x=2`$; $`y\to2-3=-1`$ cuando $`x\to0`$. ✓

## Problema 55

**Enunciado.** $`y'=3\sqrt[3]{y^2}`$; $`y(2)=0`$.

**Solución.**
1. **Separamos** para $`y\neq0`$: $`\dfrac{dy}{3\sqrt[3]{y^2}}=dx`$, $`\sqrt[3]{y}=x+C`$, $`y=(x+C)^3`$.
2. **La solución perdida** $`y=0`$ es [singular](<Filippov — teoría.md#soluciones-perdidas-y-singulares>): en cada uno de sus puntos $`(c,0)`$ la toca la parábola cúbica $`y=(x-c)^3`$.
3. **La unicidad falla** ([teorema](<Filippov — teoría.md#existencia-y-unicidad>)): $`f=3\sqrt[3]{y^2}`$, $`f'_y=\dfrac{2}{\sqrt[3]{y}}`$ no está acotada cerca de $`y=0`$.
4. **Soluciones del problema de Cauchy.** Por el punto $`(2,0)`$ pasan $`y=(x-2)^3`$, $`y=0`$ y soluciones compuestas: para cualesquiera $`a\le2\le b`$
```math
y=\begin{cases}(x-a)^3, & x<a,\\ 0, & a\le x\le b,\\ (x-b)^3, & x>b\end{cases}
```
(y las variantes sin el trozo cúbico izquierdo o sin el derecho).

**Respuesta:** el problema de Cauchy tiene infinitas soluciones: $`y=(x-2)^3`$, $`y=0`$ y las soluciones compuestas de arriba.

**Comprobación.** $`y=(x-c)^3`$: $`y'=3(x-c)^2=3\sqrt[3]{(x-c)^6}=3\sqrt[3]{y^2}`$. ✓ El pegado es suave: en los puntos $`a`$ y $`b`$ ambos trozos tienen $`y=0`$ e $`y'=0`$. ✓

## Problema 56

**Enunciado.** $`xy'+y=y^2`$; $`y(1)=0{,}5`$.

**Solución.**
1. **Separamos:** $`xy'=y^2-y`$, $`\dfrac{dy}{y(y-1)}=\dfrac{dx}{x}`$.
2. **Integramos.** Como $`\dfrac1{y(y-1)}=\dfrac1{y-1}-\dfrac1y`$, resulta $`\ln\left|\dfrac{y-1}{y}\right|=\ln|x|+c`$, $`\dfrac{y-1}{y}=Cx`$, $`y=\dfrac{1}{1-Cx}`$.
3. **Soluciones perdidas:** $`y=1`$ está incluida para $`C=0`$, $`y=0`$ aparte; ninguna pasa por el punto $`(1;\,0{,}5)`$.
4. **Condición inicial:** $`\dfrac1{1-C}=\dfrac12`$, $`C=-1`$.

**Respuesta:** $`y=\dfrac1{1+x}`$.

**Comprobación.** $`y'=-\dfrac1{(1+x)^2}`$, $`xy'+y=\dfrac{-x+1+x}{(1+x)^2}=\dfrac1{(1+x)^2}=y^2`$; $`y(1)=\dfrac12`$. ✓

## Problema 57

**Enunciado.** $`2x^2yy'+y^2=2`$.

**Solución.**
1. **Separamos:** $`2x^2yy'=2-y^2`$, $`\dfrac{2y\,dy}{2-y^2}=\dfrac{dx}{x^2}`$.
2. **Integramos:** $`-\ln|2-y^2|=-\dfrac1x+c`$, $`2-y^2=Ce^{1/x}`$.
3. **Soluciones perdidas:** $`y=\pm\sqrt2`$ están incluidas para $`C=0`$; la recta $`x=0`$ es una curva integral (en la forma $`2x^2y\,dy+(y^2-2)\,dx=0`$, en $`x=0`$ tenemos $`dx=0`$).

**Respuesta:** $`y^2=2-Ce^{1/x}`$; $`x=0`$.

**Comprobación.** $`2yy'=-Ce^{1/x}\cdot\left(-\dfrac1{x^2}\right)=\dfrac{Ce^{1/x}}{x^2}=\dfrac{2-y^2}{x^2}`$, es decir, $`2x^2yy'+y^2=2`$. ✓

## Problema 58

**Enunciado.** $`y'-xy^2=2xy`$.

**Solución.**
1. **Separamos:** $`y'=xy(y+2)`$, $`\dfrac{dy}{y(y+2)}=x\,dx`$.
2. **Integramos.** Como $`\dfrac1{y(y+2)}=\dfrac12\left(\dfrac1y-\dfrac1{y+2}\right)`$, resulta $`\dfrac12\ln\left|\dfrac{y}{y+2}\right|=\dfrac{x^2}{2}+c`$, $`\dfrac{y+2}{y}=1+\dfrac2y=Ce^{-x^2}`$, $`y=\dfrac{2}{Ce^{-x^2}-1}`$.
3. **Soluciones perdidas:** $`y=-2`$ está incluida para $`C=0`$; $`y=0`$ aparte.

**Respuesta:** $`y=\dfrac{2}{Ce^{-x^2}-1}`$; $`y=0`$.

**Comprobación.** Sea $`w=Ce^{-x^2}-1`$; entonces $`y=\dfrac2w`$, $`w'=-2x(w+1)`$, $`y'=-\dfrac{2w'}{w^2}=\dfrac{4x(w+1)}{w^2}`$, y $`xy^2+2xy=\dfrac{4x}{w^2}+\dfrac{4x}{w}=\dfrac{4x(1+w)}{w^2}`$. ✓

## Problema 59

**Enunciado.** $`e^{-s}\left(1+\dfrac{ds}{dt}\right)=1`$.

**Solución.**
1. **Despejamos la derivada:** $`1+\dfrac{ds}{dt}=e^{s}`$, $`\dfrac{ds}{dt}=e^{s}-1`$: las variables se separan.
2. **Solución constante** $`s=0`$ (la raíz de $`e^{s}-1=0`$).
3. **Separamos e integramos:** $`\dfrac{ds}{e^{s}-1}=dt`$, $`\displaystyle\int\frac{ds}{e^s-1}=\int\frac{e^{-s}\,ds}{1-e^{-s}}=\ln\left|1-e^{-s}\right|`$, luego $`\ln|1-e^{-s}|=t+c`$, $`1-e^{-s}=Ce^{t}`$.
4. **Forma explícita:** $`s=-\ln(1-Ce^{t})`$; $`s=0`$ está incluida para $`C=0`$.

**Respuesta:** $`s=-\ln\left(1-Ce^{t}\right)`$.

**Comprobación.** $`\dfrac{ds}{dt}=\dfrac{Ce^t}{1-Ce^t}`$, $`1+\dfrac{ds}{dt}=\dfrac1{1-Ce^t}=e^{s}`$. ✓ La misma ecuación: [tarea 2, variante 7](<../Tareas/Tarea 02 — Ecuaciones de variables separables.md#variante-7>).

## Problema 60

**Enunciado.** $`z'=10^{x+z}`$.

**Solución.**
1. **Separamos:** $`z'=10^x\cdot10^z`$, $`10^{-z}\,dz=10^{x}\,dx`$.
2. **Integramos:** $`-\dfrac{10^{-z}}{\ln10}=\dfrac{10^{x}}{\ln10}-\dfrac{C}{\ln10}`$, es decir, $`10^{x}+10^{-z}=C`$.
3. **No se pierde nada:** $`10^{z}\neq0`$.

**Respuesta:** $`10^{x}+10^{-z}=C`$, es decir, $`z=-\lg\left(C-10^{x}\right)`$.

**Comprobación.** Derivamos $`10^x+10^{-z}=C`$: $`10^x\ln10-10^{-z}\ln10\cdot z'=0`$, $`z'=10^{x+z}`$. ✓ Compárese con [tarea 2, variante 9](<../Tareas/Tarea 02 — Ecuaciones de variables separables.md#variante-9>) (allí con $`a^{x+y}`$).

## Problema 61

**Enunciado.** $`x\dfrac{dx}{dt}+t=1`$.

**Solución.**
1. **Las variables ya están separadas:** $`x\,dx=(1-t)\,dt`$.
2. **Integramos:** $`\dfrac{x^2}{2}=t-\dfrac{t^2}2+c`$, es decir, $`x^2+(t-1)^2=C`$.
3. **No se pierde nada:** no hemos dividido.

**Respuesta:** $`x^2+(t-1)^2=C`$: circunferencias de centro $`(1,0)`$ en el plano $`(t,x)`$; $`x=\pm\sqrt{C-(t-1)^2}`$.

**Comprobación.** $`2x\dfrac{dx}{dt}+2(t-1)=0`$, es decir, $`x\dfrac{dx}{dt}+t=1`$. ✓

## Problema 62

**Enunciado.** $`y'=\cos(y-x)`$.

**Solución.**
1. **Cambio** ([reducción mediante un cambio](<Filippov — teoría.md#reducción-a-variables-separables-mediante-un-cambio>)): el segundo miembro depende de $`y-x`$; $`z=y-x`$, $`z'=y'-1=\cos z-1`$.
2. **Soluciones constantes:** $`\cos z=1`$, $`z=2\pi n`$, es decir, $`y=x+2\pi n`$.
3. **Separamos:** $`\dfrac{dz}{1-\cos z}=-dx`$; como $`1-\cos z=2\sin^2\dfrac z2`$ y $`\displaystyle\int\frac{dz}{2\sin^2(z/2)}=-\operatorname{ctg}\frac z2`$, resulta $`-\operatorname{ctg}\dfrac z2=-x+c`$.
4. **Volvemos a $`y`$:** $`\operatorname{ctg}\dfrac{y-x}{2}=x+C`$.

**Respuesta:** $`\operatorname{ctg}\dfrac{y-x}{2}=x+C`$; $`y=x+2\pi n`$, $`n\in\mathbb Z`$.

**Comprobación.** De la respuesta $`y=x+2\operatorname{arcctg}(x+C)`$, $`y'=1-\dfrac{2}{1+(x+C)^2}`$, y $`\cos(y-x)=\cos\left(2\operatorname{arcctg}(x+C)\right)=\dfrac{(x+C)^2-1}{(x+C)^2+1}=1-\dfrac{2}{1+(x+C)^2}`$. ✓

## Problema 63

**Enunciado.** $`y'-y=2x-3`$.

**Solución.**
1. **Cambio:** $`y'=y+2x-3`$ es función de $`y+2x`$; $`z=y+2x-3`$, $`z'=y'+2=z+2`$.
2. **Separamos:** $`\dfrac{dz}{z+2}=dx`$, $`\ln|z+2|=x+c`$, $`z+2=Ce^{x}`$; la solución constante $`z=-2`$ está incluida para $`C=0`$.
3. **Volvemos a $`y`$:** $`y+2x-1=Ce^{x}`$.

La ecuación es además [lineal](<Filippov — teoría.md#ecuaciones-lineales-de-primer-orden>): la variación de la constante da la misma respuesta.

**Respuesta:** $`y=Ce^{x}-2x+1`$.

**Comprobación.** $`y'-y=Ce^x-2-Ce^x+2x-1=2x-3`$. ✓

## Problema 64

**Enunciado.** $`(x+2y)\,y'=1`$; $`y(0)=-1`$.

**Solución.**
1. **Cambio** $`z=x+2y`$: $`z'=1+2y'=1+\dfrac2z=\dfrac{z+2}{z}`$.
2. **Solución constante** $`z=-2`$, es decir, $`y=-\dfrac x2-1`$.
3. **Separamos:** $`\dfrac{z\,dz}{z+2}=dx`$; como $`\dfrac{z}{z+2}=1-\dfrac{2}{z+2}`$, resulta $`z-2\ln|z+2|=x+c`$, es decir, $`2y-2\ln|x+2y+2|=c`$, o bien $`(x+2y+2)\,e^{-y}=C`$; la solución del paso 2 está incluida para $`C=0`$.
4. **Condición inicial:** en el punto $`(0,-1)`$ se tiene $`x+2y+2=0`$: está sobre la recta del paso 2. La función $`f=\dfrac1{x+2y}`$ es suave cerca de $`(0,-1)`$, así que la solución del problema de Cauchy es [única](<Filippov — teoría.md#existencia-y-unicidad>).

**Respuesta:** $`y=-\dfrac x2-1`$ (la integral general de la ecuación es $`(x+2y+2)\,e^{-y}=C`$).

**Comprobación.** $`y'=-\dfrac12`$, $`x+2y=-2`$, $`(x+2y)\,y'=1`$; $`y(0)=-1`$. ✓ El mismo problema, resuelto mediante $`x(y)`$: [prueba 1, variante 3, ejercicio 1](<../Pruebas/Prueba 1 — variante 3.md#ejercicio-1>).

## Problema 65

**Enunciado.** $`y'=\sqrt{4x+2y-1}`$.

**Solución.**
1. **Cambio** $`z=4x+2y-1`$: $`z'=4+2y'=4+2\sqrt z`$.
2. **No se pierde nada:** $`4+2\sqrt z>0`$.
3. **Separamos:** $`\dfrac{dz}{4+2\sqrt z}=dx`$. Con $`\sqrt z=w`$, $`dz=2w\,dw`$: $`\displaystyle\int\frac{2w\,dw}{4+2w}=\int\frac{w\,dw}{w+2}=w-2\ln(w+2)`$.
4. **Integral general:** $`\sqrt z-2\ln(\sqrt z+2)=x+C`$.

**Respuesta:** $`\sqrt{4x+2y-1}-2\ln\left(\sqrt{4x+2y-1}+2\right)=x+C`$.

**Comprobación.** Sea $`w=\sqrt{4x+2y-1}`$; entonces $`ww'=2+y'`$. De la respuesta $`w'-\dfrac{2w'}{w+2}=1`$, es decir, $`ww'=w+2`$. Por tanto $`2+y'=w+2`$ e $`y'=w=\sqrt{4x+2y-1}`$. ✓

**En los problemas 66–67, hallar las soluciones de las ecuaciones que cumplen las condiciones indicadas cuando $`x\to+\infty`$** ([condiciones dadas por límites](<Filippov — teoría.md#condiciones-dadas-por-límites-o-acotación>)).

## Problema 66

**Enunciado.** $`x^2y'-\cos2y=1`$; $`y(+\infty)=\dfrac{9\pi}{4}`$.

**Solución.**
1. **Separamos:** $`x^2y'=1+\cos2y=2\cos^2y`$, $`\dfrac{dy}{2\cos^2y}=\dfrac{dx}{x^2}`$.
2. **Integramos:** $`\dfrac12\operatorname{tg}y=-\dfrac1x+c`$, es decir, $`\operatorname{tg}y=C-\dfrac2x`$.
3. **Las soluciones constantes** $`y=\dfrac\pi2+\pi n`$ ($`\cos y=0`$) no cumplen la condición: $`\dfrac{9\pi}{4}`$ no es de esa forma.
4. **Condición cuando $`x\to+\infty`$:** $`\operatorname{tg}y\to C`$ y $`\operatorname{tg}\dfrac{9\pi}{4}=1`$, así que $`C=1`$.
5. **Rama del arcotangente:** $`y=\pi n+\operatorname{arctg}\left(1-\dfrac2x\right)\to\pi n+\dfrac\pi4`$; el límite $`\dfrac{9\pi}{4}`$ exige $`n=2`$.

**Respuesta:** $`y=2\pi+\operatorname{arctg}\left(1-\dfrac2x\right)`$.

**Comprobación.** $`y'=\dfrac{2/x^2}{1+(1-2/x)^2}`$; $`1+\cos2y=\dfrac{2}{1+\operatorname{tg}^2y}=\dfrac{2}{1+(1-2/x)^2}=x^2y'`$. ✓ Límite: $`2\pi+\operatorname{arctg}1=\dfrac{9\pi}{4}`$. ✓

## Problema 67

**Enunciado.** $`3y^2y'+16x=2xy^3`$; $`y(x)`$ acotada cuando $`x\to+\infty`$.

**Solución.**
1. **Cambio** ([reducción mediante un cambio](<Filippov — teoría.md#reducción-a-variables-separables-mediante-un-cambio>)): $`3y^2y'=(y^3)'`$, así que con $`z=y^3`$ resulta $`z'+16x=2xz`$, es decir, $`z'=2x(z-8)`$.
2. **Solución constante** $`z=8`$, es decir, $`y=2`$.
3. **Separamos:** $`\dfrac{dz}{z-8}=2x\,dx`$, $`z-8=Ce^{x^2}`$, es decir, $`y^3=8+Ce^{x^2}`$.
4. **Acotación:** si $`C\neq0`$, $`|y|\to\infty`$ cuando $`x\to+\infty`$; solo la solución con $`C=0`$ está acotada.

**Respuesta:** $`y=2`$.

**Comprobación.** $`y=2`$: $`0+16x=2x\cdot8`$. ✓ Solución general: $`3y^2y'=(y^3)'=2Cxe^{x^2}=2x(y^3-8)`$. ✓

## Problema 68

**Enunciado.** Hallar las trayectorias ortogonales a las curvas de las familias siguientes: a) $`y=Cx^2`$; b) $`y=Ce^x`$; c) $`Cx^2+y^2=1`$.

**Solución** ([trayectorias](<Filippov — teoría.md#trayectorias-ortogonales-e-isogonales>)): se escribe la ecuación de la familia, se sustituye $`y'`$ por $`-\dfrac1{y'}`$ y se resuelve.

**a)**
1. $`y'=2Cx`$, $`C=\dfrac{y}{x^2}`$, la ecuación de la familia es $`y'=\dfrac{2y}{x}`$.
2. Trayectorias: $`y'=-\dfrac{x}{2y}`$, $`2y\,dy=-x\,dx`$, $`y^2=-\dfrac{x^2}{2}+c`$.

**b)**
1. $`y'=Ce^x=y`$.
2. Trayectorias: $`y'=-\dfrac1y`$, $`y\,dy=-dx`$, $`y^2=C-2x`$.

**c)**
1. $`2Cx+2yy'=0`$, $`C=\dfrac{1-y^2}{x^2}`$, es decir, $`\dfrac{1-y^2}{x}+yy'=0`$, $`y'=\dfrac{y^2-1}{xy}`$.
2. Trayectorias: $`y'=\dfrac{xy}{1-y^2}`$, $`\dfrac{(1-y^2)\,dy}{y}=x\,dx`$, $`\ln|y|-\dfrac{y^2}{2}=\dfrac{x^2}{2}+c`$.
3. Dividimos entre $`y`$: $`y=0`$ también es una trayectoria.

**Respuesta:** a) las elipses $`x^2+2y^2=C`$; b) las parábolas $`y^2=C-2x`$; c) $`x^2+y^2-\ln y^2=C`$ e $`y=0`$.

**Comprobación.** a) $`d(x^2+2y^2)=0`$ da $`y'=-\dfrac{x}{2y}`$, y $`-\dfrac{x}{2y}\cdot\dfrac{2y}{x}=-1`$. ✓ b) $`y^2=C-2x`$: $`2yy'=-2`$, es decir, $`y'=-\dfrac1y`$, y $`-\dfrac1y\cdot y=-1`$. ✓ c) $`d\left(x^2+y^2-\ln y^2\right)=2x\,dx+\left(2y-\dfrac2y\right)dy=0`$, es decir, $`y'=\dfrac{xy}{1-y^2}`$, y $`\dfrac{xy}{1-y^2}\cdot\dfrac{y^2-1}{xy}=-1`$. ✓
