---
id: filippov-05
type: filippov
status: checked-with-sympy
tags:
- filippov
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Filippov §5 — Ecuaciones lineales de primer orden

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Filippov/Filippov §5 — Ecuaciones lineales de primer orden.md`](<../../../diffeq/es/Filippov/Filippov §5 — Ecuaciones lineales de primer orden.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/Филиппов/Филиппов §5 — Линейные уравнения первого порядка.md>) · [EN](<../../en/Filippov/Filippov §5 — First-order linear equations.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — libro de problemas de A. F. Filippov**
>
> Problemas 136–156, 161–172 y 178–184 del § 5 de «Problemas de ecuaciones diferenciales» de A. F. Filippov (justo los de la lista recibida). Los pasos de las soluciones enlazan con la [teoría breve](<Filippov — teoría.md>); cada respuesta está comprobada con sympy (`python3 scripts/check_solutions.py`).

Navegación: [índice](<Filippov — índice.md>) · [teoría](<Filippov — teoría.md>) · anterior: [§4](<Filippov §4 — Ecuaciones homogéneas.md>) · siguiente: [§6](<Filippov §6 — Ecuaciones exactas y factor integrante.md>)

**Resolver las ecuaciones 136–156.** Las ecuaciones lineales se resuelven por [variación de la constante](<Filippov — teoría.md#ecuaciones-lineales-de-primer-orden>); en los problemas 145–150 la ecuación es lineal en $`x(y)`$, en los 151–156 son [ecuaciones de Bernoulli](<Filippov — teoría.md#ecuación-de-bernoulli>).

## Problema 136

**Enunciado.** $`xy'-2y=2x^4`$.

**Solución.**
1. **Tipo:** [lineal](<Filippov — teoría.md#ecuaciones-lineales-de-primer-orden>), $`y'-\dfrac{2}{x}\,y=2x^3`$.
2. **Homogénea:** $`\dfrac{dy}{y}=\dfrac{2\,dx}{x}`$, $`y=Cx^2`$.
3. **Variación de la constante:** $`C'x^2=2x^3`$, $`C'=2x`$, $`C=x^2+C_1`$.

**Respuesta:** $`y=x^4+Cx^2`$.

**Comprobación.** $`xy'-2y=x(4x^3+2Cx)-2x^4-2Cx^2=2x^4`$. ✓

## Problema 137

**Enunciado.** $`(2x+1)\,y'=4x+2y`$.

**Solución.**
1. **Tipo:** lineal, $`y'-\dfrac{2}{2x+1}\,y=\dfrac{4x}{2x+1}`$.
2. **Homogénea:** $`\dfrac{dy}{y}=\dfrac{2\,dx}{2x+1}`$, $`y=C(2x+1)`$.
3. **Variación:** $`C'(2x+1)=\dfrac{4x}{2x+1}`$, $`C'=\dfrac{4x}{(2x+1)^2}=\dfrac{2}{2x+1}-\dfrac{2}{(2x+1)^2}`$, $`C=\ln|2x+1|+\dfrac{1}{2x+1}+C_1`$.

**Respuesta:** $`y=(2x+1)\ln|2x+1|+1+C(2x+1)`$.

**Comprobación.** $`y'=2\ln|2x+1|+2+2C`$; $`(2x+1)y'=2(2x+1)\ln|2x+1|+2(2x+1)+2C(2x+1)`$, mientras que $`4x+2y=4x+2(2x+1)\ln|2x+1|+2+2C(2x+1)`$: lo mismo, porque $`2(2x+1)=4x+2`$. ✓

## Problema 138

**Enunciado.** $`y'+y\operatorname{tg}x=\sec x`$.

**Solución.**
1. **Homogénea:** $`\dfrac{dy}{y}=-\operatorname{tg}x\,dx`$, $`y=C\cos x`$.
2. **Variación:** $`C'\cos x=\dfrac{1}{\cos x}`$, $`C'=\dfrac{1}{\cos^2x}`$, $`C=\operatorname{tg}x+C_1`$.

**Respuesta:** $`y=\sin x+C\cos x`$.

**Comprobación.** $`y'+y\operatorname{tg}x=\cos x-C\sin x+\dfrac{\sin^2x}{\cos x}+C\sin x=\dfrac{\cos^2x+\sin^2x}{\cos x}=\sec x`$. ✓

## Problema 139

**Enunciado.** $`(xy+e^x)\,dx-x\,dy=0`$.

**Solución.**
1. **Tipo:** $`xy'=xy+e^x`$, es decir, la ecuación lineal $`y'-y=\dfrac{e^x}{x}`$.
2. **Homogénea:** $`y=Ce^{x}`$.
3. **Variación:** $`C'e^x=\dfrac{e^x}{x}`$, $`C=\ln|x|+C_1`$.
4. **Dividimos entre $`x`$:** la recta $`x=0`$ es una curva integral ($`dx=0`$, $`-x\,dy=0`$).

**Respuesta:** $`y=e^{x}\left(\ln|x|+C\right)`$; $`x=0`$.

**Comprobación.** $`xy'=xe^x(\ln|x|+C)+e^x=xy+e^x`$. ✓

## Problema 140

**Enunciado.** $`x^2y'+xy+1=0`$.

**Solución.**
1. **Tipo:** lineal, $`y'+\dfrac yx=-\dfrac{1}{x^2}`$.
2. **Homogénea:** $`y=\dfrac Cx`$.
3. **Variación:** $`\dfrac{C'}{x}=-\dfrac1{x^2}`$, $`C'=-\dfrac1x`$, $`C=-\ln|x|+C_1`$.

**Respuesta:** $`y=\dfrac{C-\ln|x|}{x}`$.

**Comprobación.** $`y'=\dfrac{-1-C+\ln|x|}{x^2}`$; $`x^2y'+xy+1=-1-C+\ln|x|+C-\ln|x|+1=0`$. ✓

## Problema 141

**Enunciado.** $`y=x(y'-x\cos x)`$.

**Solución.**
1. **Tipo:** $`xy'=y+x^2\cos x`$, es decir, la ecuación lineal $`y'-\dfrac yx=x\cos x`$.
2. **Homogénea:** $`y=Cx`$.
3. **Variación:** $`C'x=x\cos x`$, $`C=\sin x+C_1`$.

**Respuesta:** $`y=x(\sin x+C)`$.

**Comprobación.** $`x(y'-x\cos x)=x(\sin x+C+x\cos x-x\cos x)=y`$. ✓

## Problema 142

**Enunciado.** $`2x(x^2+y)\,dx=dy`$.

**Solución.**
1. **Tipo:** $`y'=2x^3+2xy`$, es decir, la ecuación lineal $`y'-2xy=2x^3`$.
2. **Homogénea:** $`y=Ce^{x^2}`$.
3. **Variación:** $`C'e^{x^2}=2x^3`$, $`C'=2x^3e^{-x^2}`$. Con $`t=x^2`$: $`\displaystyle\int2x^3e^{-x^2}dx=\int te^{-t}dt=-(t+1)e^{-t}`$, es decir, $`C=-(x^2+1)e^{-x^2}+C_1`$.

**Respuesta:** $`y=Ce^{x^2}-x^2-1`$.

**Comprobación.** $`y'=2Cxe^{x^2}-2x`$, $`2x(x^2+y)=2x\left(Ce^{x^2}-1\right)=y'`$. ✓

## Problema 143

**Enunciado.** $`(xy'-1)\ln x=2y`$.

**Solución.**
1. **Tipo:** $`y'-\dfrac{2y}{x\ln x}=\dfrac1x`$: lineal.
2. **Homogénea:** $`\dfrac{dy}{y}=\dfrac{2\,dx}{x\ln x}`$, $`\ln|y|=2\ln|\ln x|+c`$, $`y=C\ln^2x`$.
3. **Variación:** $`C'\ln^2x=\dfrac1x`$, $`C=-\dfrac{1}{\ln x}+C_1`$.

**Respuesta:** $`y=C\ln^2x-\ln x`$.

**Comprobación.** $`xy'=2C\ln x-1`$, $`(xy'-1)\ln x=2C\ln^2x-2\ln x=2y`$. ✓

## Problema 144

**Enunciado.** $`xy'+(x+1)\,y=3x^2e^{-x}`$.

**Solución.**
1. **Tipo:** lineal, $`y'+\left(1+\dfrac1x\right)y=3xe^{-x}`$.
2. **Homogénea:** $`\ln|y|=-x-\ln|x|+c`$, $`y=\dfrac{Ce^{-x}}{x}`$.
3. **Variación:** $`\dfrac{C'e^{-x}}{x}=3xe^{-x}`$, $`C'=3x^2`$, $`C=x^3+C_1`$.

**Respuesta:** $`y=\dfrac{(x^3+C)\,e^{-x}}{x}`$.

**Comprobación.** $`xy=(x^3+C)e^{-x}`$, $`(xy)'=3x^2e^{-x}-(x^3+C)e^{-x}`$, es decir, $`xy'+y=3x^2e^{-x}-xy`$, $`xy'+(x+1)y=3x^2e^{-x}`$. ✓

## Problema 145

**Enunciado.** $`(x+y^2)\,dy=y\,dx`$.

**Solución.**
1. **Tipo:** no lineal en $`y(x)`$, pero [[Filippov — teoría#Ecuaciones lineales de primer orden|lineal en $`x(y)`$]]: $`\dfrac{dx}{dy}=\dfrac{x+y^2}{y}=\dfrac xy+y`$.
2. **Homogénea:** $`x=Cy`$.
3. **Variación:** $`C'y=y`$, $`C=y+C_1`$.
4. **Dividimos entre $`y`$:** $`y=0`$ es solución ($`dy=0`$, $`y\,dx=0`$).

**Respuesta:** $`x=y^2+Cy`$; $`y=0`$.

**Comprobación.** $`x'_y=2y+C=\dfrac{y^2+Cy+y^2}{y}=\dfrac{x+y^2}{y}`$. ✓ El mismo ejemplo: [guía de recuperación de la prueba 1, ejemplo 3.2](<../Pruebas/Prueba 1 — preparación para la recuperación.md#ejemplo-32>).

## Problema 146

**Enunciado.** $`(2e^y-x)\,y'=1`$.

**Solución.**
1. **Tipo:** lineal en $`x(y)`$: $`\dfrac{dx}{dy}=2e^y-x`$, es decir, $`x'+x=2e^{y}`$.
2. **Homogénea:** $`x=Ce^{-y}`$.
3. **Variación:** $`C'e^{-y}=2e^{y}`$, $`C'=2e^{2y}`$, $`C=e^{2y}+C_1`$.

**Respuesta:** $`x=e^{y}+Ce^{-y}`$.

**Comprobación.** $`x'_y=e^{y}-Ce^{-y}=2e^{y}-x`$. ✓

## Problema 147

**Enunciado.** $`(\sin^2y+x\operatorname{ctg}y)\,y'=1`$.

**Solución.**
1. **Tipo:** lineal en $`x(y)`$: $`x'-x\operatorname{ctg}y=\sin^2y`$.
2. **Homogénea:** $`\dfrac{dx}{x}=\operatorname{ctg}y\,dy`$, $`x=C\sin y`$.
3. **Variación:** $`C'\sin y=\sin^2y`$, $`C'=\sin y`$, $`C=-\cos y+C_1`$.

**Respuesta:** $`x=\sin y\,(C-\cos y)`$.

**Comprobación.** $`x'_y=\cos y\,(C-\cos y)+\sin^2y`$, mientras que $`x\operatorname{ctg}y+\sin^2y=\cos y\,(C-\cos y)+\sin^2y`$. ✓

## Problema 148

**Enunciado.** $`(2x+y)\,dy=y\,dx+4\ln y\,dy`$.

**Solución.**
1. **Tipo:** lineal en $`x(y)`$: $`y\dfrac{dx}{dy}=2x+y-4\ln y`$, es decir, $`x'-\dfrac{2x}{y}=1-\dfrac{4\ln y}{y}`$.
2. **Homogénea:** $`x=Cy^2`$.
3. **Variación:** $`C'y^2=1-\dfrac{4\ln y}{y}`$, $`C'=\dfrac1{y^2}-\dfrac{4\ln y}{y^3}`$. Por partes $`\displaystyle\int\frac{4\ln y}{y^3}dy=-\frac{2\ln y}{y^2}-\frac{1}{y^2}`$, así que $`C=-\dfrac1y+\dfrac{2\ln y}{y^2}+\dfrac1{y^2}+C_1`$.
4. **Reunimos la respuesta:** $`x=C_1y^2-y+2\ln y+1`$; dividimos entre $`y`$, pero $`y>0`$ por el $`\ln y`$.

**Respuesta:** $`x=Cy^2-y+2\ln y+1`$.

**Comprobación.** $`x'_y=2Cy-1+\dfrac2y`$, y $`\dfrac{2x}{y}+1-\dfrac{4\ln y}{y}=2Cy-2+\dfrac{4\ln y}{y}+\dfrac2y+1-\dfrac{4\ln y}{y}=2Cy-1+\dfrac2y`$. ✓ Una ecuación parecida: [prueba 1, variante 3, ejercicio 3](<../Pruebas/Prueba 1 — variante 3.md#ejercicio-3>) (con el signo opuesto en $`4\ln y\,dy`$).

## Problema 149

**Enunciado.** $`y'=\dfrac{y}{3x-y^2}`$.

**Solución.**
1. **Tipo:** lineal en $`x(y)`$: $`\dfrac{dx}{dy}=\dfrac{3x-y^2}{y}=\dfrac{3x}{y}-y`$.
2. **Homogénea:** $`x=Cy^3`$.
3. **Variación:** $`C'y^3=-y`$, $`C'=-\dfrac{1}{y^2}`$, $`C=\dfrac1y+C_1`$.
4. **Dividimos entre $`y`$:** $`y=0`$ es solución.

**Respuesta:** $`x=Cy^3+y^2`$; $`y=0`$.

**Comprobación.** $`x'_y=3Cy^2+2y=\dfrac{3(Cy^3+y^2)-y^2}{y}=\dfrac{3x-y^2}{y}`$. ✓

## Problema 150

**Enunciado.** $`(1-2xy)\,y'=y(y-1)`$.

**Solución.**
1. **Tipo:** lineal en $`x(y)`$: $`\dfrac{dx}{dy}=\dfrac{1-2xy}{y(y-1)}`$, es decir, $`x'+\dfrac{2x}{y-1}=\dfrac{1}{y(y-1)}`$.
2. **Homogénea:** $`\dfrac{dx}{x}=-\dfrac{2\,dy}{y-1}`$, $`x=\dfrac{C}{(y-1)^2}`$.
3. **Variación:** $`\dfrac{C'}{(y-1)^2}=\dfrac{1}{y(y-1)}`$, $`C'=\dfrac{y-1}{y}=1-\dfrac1y`$, $`C=y-\ln|y|+C_1`$.
4. **Dividimos entre $`y(y-1)`$:** $`y=0`$ e $`y=1`$ son soluciones ($`y'=0`$ e $`y(y-1)=0`$).

**Respuesta:** $`x(y-1)^2=y-\ln|y|+C`$; $`y=0`$; $`y=1`$.

**Comprobación.** Derivamos respecto de $`y`$: $`x'(y-1)^2+2x(y-1)=1-\dfrac1y=\dfrac{y-1}{y}`$, es decir, $`x'=\dfrac{1-2xy}{y(y-1)}`$. ✓

## Problema 151

**Enunciado.** $`y'+2y=y^2e^x`$.

**Solución.**
1. **Tipo:** [ecuación de Bernoulli](<Filippov — teoría.md#ecuación-de-bernoulli>), $`n=2`$; $`y=0`$ es solución.
2. **Cambio** $`z=\dfrac1y`$, $`z'=-\dfrac{y'}{y^2}`$: dividiendo entre $`y^2`$, $`\dfrac{y'}{y^2}+\dfrac2y=e^x`$, es decir, $`-z'+2z=e^x`$, $`z'-2z=-e^x`$.
3. **Lineal:** la solución homogénea es $`z=Ce^{2x}`$; $`C'e^{2x}=-e^x`$, $`C=e^{-x}+C_1`$; $`z=e^x+Ce^{2x}`$.

**Respuesta:** $`y=\dfrac{1}{e^x+Ce^{2x}}`$; $`y=0`$.

**Comprobación.** $`z=\dfrac1y=e^x+Ce^{2x}`$: $`z'-2z=e^x+2Ce^{2x}-2e^x-2Ce^{2x}=-e^x`$, que equivale a la ecuación para $`y\neq0`$. ✓

## Problema 152

**Enunciado.** $`(x+1)(y'+y^2)=-y`$.

**Solución.**
1. **Tipo:** $`y'+\dfrac{y}{x+1}=-y^2`$: ecuación de Bernoulli, $`n=2`$; $`y=0`$ es solución.
2. **Cambio** $`z=\dfrac1y`$: $`-z'+\dfrac{z}{x+1}=-1`$, es decir, $`z'-\dfrac{z}{x+1}=1`$.
3. **Lineal:** $`z=C(x+1)`$; $`C'(x+1)=1`$, $`C=\ln|x+1|+C_1`$; $`z=(x+1)\left(\ln|x+1|+C\right)`$.
4. **La recta $`x=-1`$** es una curva integral (en la forma $`(x+1)\,dy+\left((x+1)y^2+y\right)dx=0`$, en $`x=-1`$ tenemos $`dx=0`$).

**Respuesta:** $`y=\dfrac{1}{(x+1)\left(\ln|x+1|+C\right)}`$; $`y=0`$; $`x=-1`$.

**Comprobación.** $`z'=\ln|x+1|+C+1=\dfrac{z}{x+1}+1`$. ✓

## Problema 153

**Enunciado.** $`y'=y^4\cos x+y\operatorname{tg}x`$.

**Solución.**
1. **Tipo:** ecuación de Bernoulli, $`n=4`$; $`y=0`$ es solución.
2. **Cambio** $`z=y^{-3}`$, $`z'=-3y^{-4}y'`$: $`-\dfrac{z'}{3}=\cos x+z\operatorname{tg}x`$, es decir, $`z'+3z\operatorname{tg}x=-3\cos x`$.
3. **Homogénea:** $`\dfrac{dz}{z}=-3\operatorname{tg}x\,dx`$, $`z=C\cos^3x`$.
4. **Variación:** $`C'\cos^3x=-3\cos x`$, $`C'=-\dfrac{3}{\cos^2x}`$, $`C=-3\operatorname{tg}x+C_1`$.

**Respuesta:** $`\dfrac{1}{y^3}=\cos^3x\,(C-3\operatorname{tg}x)`$; $`y=0`$.

**Comprobación.** $`z=\cos^3x\,(C-3\operatorname{tg}x)=C\cos^3x-3\sin x\cos^2x`$: $`z'=-3C\cos^2x\sin x-3\cos^3x+6\sin^2x\cos x`$, $`3z\operatorname{tg}x=3C\cos^2x\sin x-9\sin^2x\cos x`$; la suma es $`-3\cos^3x-3\sin^2x\cos x=-3\cos x`$. ✓ La misma ecuación: [versión de demostración de la prueba 1, ejercicio 3](<../Pruebas/Prueba 1 — versión de demostración.md#ejercicio-3>).

## Problema 154

**Enunciado.** $`xy^2y'=x^2+y^3`$.

**Solución.**
1. **Tipo:** $`y'-\dfrac yx=xy^{-2}`$: ecuación de Bernoulli, $`n=-2`$.
2. **Cambio** $`z=y^3`$, $`z'=3y^2y'`$: $`\dfrac{xz'}{3}=x^2+z`$, es decir, $`z'-\dfrac{3z}{x}=3x`$.
3. **Lineal:** $`z=Cx^3`$; $`C'x^3=3x`$, $`C=-\dfrac3x+C_1`$; $`z=Cx^3-3x^2`$.
4. **La recta $`x=0`$** es una curva integral ($`dx=0`$ en la forma $`xy^2\,dy-(x^2+y^3)\,dx=0`$).

**Respuesta:** $`y^3=Cx^3-3x^2`$; $`x=0`$.

**Comprobación.** $`z=y^3`$: $`xz'=3Cx^3-6x^2=3x^2+3(Cx^3-3x^2)=3x^2+3z`$, es decir, $`xy^2y'=x^2+y^3`$. ✓

## Problema 155

**Enunciado.** $`xy\,dy=(y^2+x)\,dx`$.

**Solución.**
1. **Tipo:** $`y'=\dfrac yx+\dfrac1y`$: ecuación de Bernoulli, $`n=-1`$.
2. **Cambio** $`z=y^2`$, $`z'=2yy'`$: $`z'=\dfrac{2z}{x}+2`$.
3. **Lineal:** $`z=Cx^2`$; $`C'x^2=2`$, $`C=-\dfrac2x+C_1`$; $`z=Cx^2-2x`$.
4. **La recta $`x=0`$** es una curva integral.

**Respuesta:** $`y^2=Cx^2-2x`$; $`x=0`$.

**Comprobación.** $`2yy'=2Cx-2`$, $`xy\,y'=Cx^2-x=y^2+x`$. ✓

## Problema 156

**Enunciado.** $`xy'-2x^2\sqrt y=4y`$.

**Solución.**
1. **Tipo:** $`y'-\dfrac{4y}{x}=2x\sqrt y`$: ecuación de Bernoulli, $`n=\dfrac12`$; $`y=0`$ es solución.
2. **Cambio** $`z=\sqrt y`$, $`y'=2zz'`$: $`2zz'-\dfrac{4z^2}{x}=2xz`$, es decir, $`z'-\dfrac{2z}{x}=x`$.
3. **Lineal:** $`z=Cx^2`$; $`C'x^2=x`$, $`C=\ln|x|+C_1`$; $`z=x^2\left(\ln|x|+C\right)`$.
4. **Signo:** $`z=\sqrt y\ge0`$, así que $`\ln|x|+C\ge0`$.

**Respuesta:** $`y=x^4\left(\ln|x|+C\right)^2`$ con $`\ln|x|+C\ge0`$; $`y=0`$.

**Comprobación.** $`z'=2x(\ln|x|+C)+x=\dfrac{2z}{x}+x`$. ✓

## Problemas 161–166: cambio de variables o derivación

**Mediante un cambio de variables o derivando, reducir las ecuaciones 161–166 a lineales y resolverlas.**

## Problema 161

**Enunciado.** $`x\,dx=(x^2-2y+1)\,dy`$.

**Solución.**
1. **Cambio** $`z=x^2`$, $`dz=2x\,dx`$: $`\dfrac{dz}{2}=(z-2y+1)\,dy`$, es decir, $`z'_y-2z=2-4y`$: [lineal](<Filippov — teoría.md#ecuaciones-lineales-de-primer-orden>) en $`z(y)`$.
2. **Homogénea:** $`z=Ce^{2y}`$.
3. **Una solución particular** por tanteo $`z=Ay+B`$: $`A-2Ay-2B=2-4y`$, $`A=2`$, $`B=0`$.

**Respuesta:** $`x^2=Ce^{2y}+2y`$.

**Comprobación.** $`2x\,dx=(2Ce^{2y}+2)\,dy=2(x^2-2y+1)\,dy`$. ✓

## Problema 162

**Enunciado.** $`(x+1)(yy'-1)=y^2`$.

**Solución.**
1. **Cambio** $`z=y^2`$, $`z'=2yy'`$: $`(x+1)\left(\dfrac{z'}{2}-1\right)=z`$, es decir, $`z'-\dfrac{2z}{x+1}=2`$.
2. **Homogénea:** $`z=C(x+1)^2`$.
3. **Variación:** $`C'(x+1)^2=2`$, $`C=-\dfrac{2}{x+1}+C_1`$; $`z=C(x+1)^2-2(x+1)`$.
4. **La recta $`x=-1`$** es una curva integral.

**Respuesta:** $`y^2=C(x+1)^2-2(x+1)`$; $`x=-1`$.

**Comprobación.** $`2yy'=2C(x+1)-2`$, $`(x+1)(yy'-1)=C(x+1)^2-2(x+1)=y^2`$. ✓

## Problema 163

**Enunciado.** $`x\left(e^y-y'\right)=2`$.

**Solución.**
1. **Cambio** $`z=e^{-y}`$, $`z'=-e^{-y}y'`$: de $`y'=e^y-\dfrac2x`$ resulta $`z'=-1+\dfrac{2z}{x}`$, es decir, $`z'-\dfrac{2z}{x}=-1`$.
2. **Homogénea:** $`z=Cx^2`$.
3. **Variación:** $`C'x^2=-1`$, $`C=\dfrac1x+C_1`$; $`z=Cx^2+x`$.

**Respuesta:** $`y=-\ln\left(Cx^2+x\right)`$.

**Comprobación.** $`y'=-\dfrac{2Cx+1}{Cx^2+x}`$, $`e^y=\dfrac{1}{Cx^2+x}`$, $`x(e^y-y')=\dfrac{x(2Cx+2)}{Cx^2+x}=2`$. ✓

## Problema 164

**Enunciado.** $`(x^2-1)\,y'\sin y+2x\cos y=2x-2x^3`$.

**Solución.**
1. **Cambio** $`z=\cos y`$, $`z'=-y'\sin y`$: $`-(x^2-1)z'+2xz=2x-2x^3`$, es decir, $`z'-\dfrac{2x}{x^2-1}\,z=2x`$.
2. **Homogénea:** $`\dfrac{dz}{z}=\dfrac{2x\,dx}{x^2-1}`$, $`z=C(x^2-1)`$.
3. **Variación:** $`C'(x^2-1)=2x`$, $`C=\ln|x^2-1|+C_1`$.

**Respuesta:** $`\cos y=(x^2-1)\left(\ln|x^2-1|+C\right)`$.

**Comprobación.** $`z'=2x\left(\ln|x^2-1|+C\right)+2x=\dfrac{2xz}{x^2-1}+2x`$. ✓

## Problema 165

**Enunciado.** $`y(x)=\displaystyle\int_0^x y(t)\,dt+x+1`$.

**Solución** ([ecuaciones integrales](<Filippov — teoría.md#ecuaciones-integrales>)).
1. **Condición inicial:** en $`x=0`$ la integral se anula, $`y(0)=1`$.
2. **Derivamos:** $`y'=y+1`$.
3. **Resolvemos:** $`y+1=Ce^{x}`$; $`y(0)=C-1=1`$, $`C=2`$.

**Respuesta:** $`y=2e^{x}-1`$.

**Comprobación.** $`\displaystyle\int_0^x(2e^t-1)\,dt+x+1=2e^x-2-x+x+1=2e^x-1`$. ✓

## Problema 166

**Enunciado.** $`\displaystyle\int_0^x(x-t)\,y(t)\,dt=2x+\int_0^x y(t)\,dt`$.

**Solución.**
1. **Derivamos:** $`\dfrac{d}{dx}\displaystyle\int_0^x(x-t)\,y(t)\,dt=\int_0^x y(t)\,dt`$, así que $`\displaystyle\int_0^x y(t)\,dt=2+y(x)`$.
2. **Condición inicial:** en $`x=0`$: $`0=2+y(0)`$, $`y(0)=-2`$.
3. **Derivamos otra vez:** $`y=y'`$, $`y=Ce^{x}`$; $`y(0)=-2`$, $`C=-2`$.

**Respuesta:** $`y=-2e^{x}`$.

**Comprobación.** $`\displaystyle\int_0^x(x-t)(-2e^t)\,dt=-2(e^x-1-x)`$ y $`2x+\int_0^x(-2e^t)\,dt=2x-2e^x+2`$: lo mismo. ✓

## Problemas 167–171: ecuaciones de Riccati

**En los problemas 167–171, hallar por tanteo una solución particular, reducir las [ecuaciones de Riccati](<Filippov — teoría.md#ecuación-de-riccati>) dadas a ecuaciones de Bernoulli y resolverlas.**

## Problema 167

**Enunciado.** $`x^2y'+xy+x^2y^2=4`$.

**Solución.**
1. **Una solución particular** de la forma $`y=\dfrac ax`$: $`-a+a+a^2=4`$, $`a=\pm2`$. Tomamos $`y_1=\dfrac2x`$.
2. **Cambio** $`y=\dfrac2x+z`$: $`x^2z'+5xz+x^2z^2=0`$, es decir, $`z'+\dfrac{5z}{x}=-z^2`$: Bernoulli.
3. **Cambio** $`w=\dfrac1z`$: $`w'-\dfrac{5w}{x}=1`$; $`w=Cx^5`$, $`C'x^5=1`$, $`C=-\dfrac{1}{4x^4}+C_1`$, $`w=C_1x^5-\dfrac x4`$.
4. **Reunimos:** $`z=\dfrac{4}{4C_1x^5-x}`$, es decir, $`y=\dfrac2x+\dfrac{4}{Cx^5-x}`$; $`y_1`$ ($`z=0`$) aparte, e $`y=-\dfrac2x`$ está incluida para $`C=0`$.

**Respuesta:** $`y=\dfrac2x+\dfrac{4}{Cx^5-x}`$; $`y=\dfrac2x`$.

**Comprobación.** $`y=\dfrac2x`$: $`-2+2+4=4`$. ✓ La solución general está comprobada con sympy por sustitución. ✓

## Problema 168

**Enunciado.** $`3y'+y^2+\dfrac{2}{x^2}=0`$.

**Solución.**
1. **Una solución particular** $`y=\dfrac ax`$: $`-\dfrac{3a}{x^2}+\dfrac{a^2}{x^2}+\dfrac{2}{x^2}=0`$, $`a^2-3a+2=0`$, $`a=1`$ o $`a=2`$. Tomamos $`y_1=\dfrac1x`$.
2. **Cambio** $`y=\dfrac1x+z`$: $`3z'+\dfrac{2z}{x}+z^2=0`$: Bernoulli.
3. **Cambio** $`w=\dfrac1z`$: $`w'-\dfrac{2w}{3x}=\dfrac13`$; $`w=Cx^{2/3}`$, $`C'x^{2/3}=\dfrac13`$, $`C=x^{1/3}+C_1`$, $`w=x+Cx^{2/3}`$.

**Respuesta:** $`y=\dfrac1x+\dfrac{1}{x+Cx^{2/3}}`$; $`y=\dfrac1x`$.

**Comprobación.** $`y=\dfrac1x`$: $`-\dfrac{3}{x^2}+\dfrac1{x^2}+\dfrac2{x^2}=0`$. ✓ Para $`C=0`$ se obtiene la segunda solución particular $`y=\dfrac2x`$: $`-\dfrac6{x^2}+\dfrac4{x^2}+\dfrac2{x^2}=0`$. ✓

## Problema 169

**Enunciado.** $`xy'-(2x+1)\,y+y^2=-x^2`$.

**Solución.**
1. **Una solución particular** $`y=ax+b`$: en $`x^2`$: $`a^2-2a=-1`$, $`a=1`$; en $`x`$: $`-2b+2ab=0`$; término independiente $`b^2-b=0`$. Sirven $`y=x`$ e $`y=x+1`$. Tomamos $`y_1=x`$.
2. **Cambio** $`y=x+z`$: $`xz'-z+z^2=0`$, es decir, $`z'-\dfrac zx=-\dfrac{z^2}{x}`$: Bernoulli.
3. **Cambio** $`w=\dfrac1z`$: $`w'+\dfrac wx=\dfrac1x`$; $`w=\dfrac Cx`$, $`C'=1`$, $`w=\dfrac{x+C}{x}`$, $`z=\dfrac{x}{x+C}`$.

**Respuesta:** $`y=x+\dfrac{x}{x+C}`$; $`y=x`$.

**Comprobación.** $`y=x`$: $`x-2x^2-x+x^2=-x^2`$. ✓ Para $`C=0`$ se obtiene $`y=x+1`$: $`x-(2x+1)(x+1)+(x+1)^2=-x^2`$. ✓

## Problema 170

**Enunciado.** $`y'-2xy+y^2=5-x^2`$.

**Solución.**
1. **Una solución particular** $`y=ax+b`$: en $`x^2`$: $`a^2-2a=-1`$, $`a=1`$; en $`x`$: $`2ab-2b=0`$; término independiente $`a+b^2=5`$, $`b=\pm2`$. Tomamos $`y_1=x+2`$.
2. **Cambio** $`y=x+2+z`$: $`z'+4z+z^2=0`$: Bernoulli.
3. **Cambio** $`w=\dfrac1z`$: $`w'-4w=1`$, $`w=Ce^{4x}-\dfrac14`$, es decir, $`z=\dfrac{4}{Ce^{4x}-1}`$.

**Respuesta:** $`y=x+2+\dfrac{4}{Ce^{4x}-1}`$; $`y=x+2`$.

**Comprobación.** $`y=x+2`$: $`1-2x^2-4x+x^2+4x+4=5-x^2`$. ✓ Para $`C=0`$ se obtiene $`y=x-2`$, la segunda solución particular. ✓

## Problema 171

**Enunciado.** $`y'+2ye^x-y^2=e^{2x}+e^x`$.

**Solución.**
1. **Una solución particular** $`y=ae^x`$: $`ae^x+2ae^{2x}-a^2e^{2x}=e^{2x}+e^x`$, $`a=1`$. Tomamos $`y_1=e^x`$.
2. **Cambio** $`y=e^x+z`$: $`z'-z^2=0`$; aquí las variables se separan enseguida.
3. **Resolvemos:** $`\dfrac{dz}{z^2}=dx`$, $`-\dfrac1z=x-C`$, $`z=\dfrac{1}{C-x}`$.

**Respuesta:** $`y=e^{x}+\dfrac{1}{C-x}`$; $`y=e^{x}`$.

**Comprobación.** $`y=e^x`$: $`e^x+2e^{2x}-e^{2x}=e^{2x}+e^x`$. ✓ General: $`z'=\dfrac1{(C-x)^2}=z^2`$. ✓

## Problema 172

**Enunciado.** Hallar las trayectorias ortogonales a las curvas de la familia $`y^2=Ce^x+x+1`$.

**Solución** ([trayectorias](<Filippov — teoría.md#trayectorias-ortogonales-e-isogonales>)).
1. **Ecuación de la familia:** $`2yy'=Ce^x+1=(y^2-x-1)+1`$, es decir, $`y'=\dfrac{y^2-x}{2y}`$.
2. **Trayectorias:** $`y'=-\dfrac{2y}{y^2-x}`$, es decir, $`\dfrac{dx}{dy}=-\dfrac{y^2-x}{2y}=\dfrac{x}{2y}-\dfrac y2`$: lineal en $`x(y)`$.
3. **Homogénea:** $`x=C\sqrt{|y|}`$; variación para $`y>0`$: $`C'\sqrt y=-\dfrac y2`$, $`C=-\dfrac{y^{3/2}}{3}+C_1`$.
4. **Dividimos entre $`y`$:** $`y=0`$ también es una trayectoria.

**Respuesta:** $`x=C\sqrt{|y|}-\dfrac{y^2}{3}`$; $`y=0`$.

**Comprobación.** $`x=C\sqrt y-\dfrac{y^2}3`$: $`x'_y=\dfrac{C}{2\sqrt y}-\dfrac{2y}{3}`$, y $`\dfrac{x}{2y}-\dfrac y2=\dfrac{C}{2\sqrt y}-\dfrac y6-\dfrac y2`$: coinciden. ✓

## Problemas 178–184: comportamiento de las soluciones

**En los problemas 181–183 la solución buscada se expresa mediante una integral con un límite infinito** ([condiciones dadas por límites](<Filippov — teoría.md#condiciones-dadas-por-límites-o-acotación>)).

## Problema 178

**Enunciado.** Hallar la solución de la ecuación $`y'\sin2x=2(y+\cos x)`$ que permanece acotada cuando $`x\to\dfrac\pi2`$.

**Solución.**
1. **Tipo:** lineal, $`y'-\dfrac{2y}{\sin2x}=\dfrac{2\cos x}{\sin2x}=\dfrac{1}{\sin x}`$.
2. **Homogénea:** $`\displaystyle\int\frac{2\,dx}{\sin2x}=\ln|\operatorname{tg}x|`$, así que $`y=C\operatorname{tg}x`$.
3. **Variación:** $`C'\operatorname{tg}x=\dfrac1{\sin x}`$, $`C'=\dfrac{\cos x}{\sin^2x}`$, $`C=-\dfrac{1}{\sin x}+C_1`$; $`y=C\operatorname{tg}x-\dfrac{1}{\cos x}=\dfrac{C\sin x-1}{\cos x}`$.
4. **Acotación:** cuando $`x\to\dfrac\pi2`$ el denominador tiende a $`0`$ y el numerador a $`C-1`$. La solución está acotada solo para $`C=1`$, y entonces $`\dfrac{\sin x-1}{\cos x}=-\dfrac{\cos x}{1+\sin x}\to0`$.

**Respuesta:** $`y=\dfrac{\sin x-1}{\cos x}=-\dfrac{\cos x}{1+\sin x}`$.

**Comprobación.** $`y'=\dfrac{1-\sin x}{\cos^2x}=\dfrac{1}{1+\sin x}`$; $`y'\sin2x=\dfrac{2\sin x\cos x}{1+\sin x}`$ y $`2(y+\cos x)=2\cos x\left(1-\dfrac{1}{1+\sin x}\right)=\dfrac{2\sin x\cos x}{1+\sin x}`$. ✓

## Problema 179

**Enunciado.** En la ecuación $`xy'+ay=f(x)`$ sean $`a=\text{const}>0`$ y $`f(x)\to b`$ cuando $`x\to0`$. Demostrar que solo una solución de la ecuación permanece acotada cuando $`x\to0`$, y hallar el límite de esa solución cuando $`x\to0`$.

**Solución** (para $`x>0`$; para $`x<0`$ igual).
1. **Factor integrante** $`x^{a-1}`$: $`(x^ay)'=x^{a-1}f(x)`$.
2. **Solución general:** la integral $`\displaystyle\int_0^x t^{a-1}f(t)\,dt`$ converge ($`a>0`$, $`f`$ acotada cerca de cero), luego
```math
y=Cx^{-a}+x^{-a}\int_0^x t^{a-1}f(t)\,dt.
```
3. **Acotación:** el segundo término está acotado (véase el paso 4), mientras que $`Cx^{-a}\to\infty`$ si $`C\neq0`$. Solo la solución con $`C=0`$ está acotada.
4. **Límite:** $`x^{-a}\displaystyle\int_0^x t^{a-1}f(t)\,dt-\frac ba=x^{-a}\int_0^x t^{a-1}\bigl(f(t)-b\bigr)dt`$, y en valor absoluto esto no supera $`\dfrac1a\sup\limits_{0<t<x}|f(t)-b|\to0`$.

**Respuesta:** solo la solución $`y=x^{-a}\displaystyle\int_0^x t^{a-1}f(t)\,dt`$ está acotada; su límite cuando $`x\to0`$ es $`\dfrac ba`$.

**Comprobación.** Al sustituir esta $`y`$ en la ecuación se obtiene una identidad (sympy, con $`f`$ arbitraria). Ejemplo $`f=b+x`$: $`y=\dfrac ba+\dfrac{x}{a+1}\to\dfrac ba`$. ✓

## Problema 180

**Enunciado.** En la ecuación del problema anterior sean $`a=\text{const}<0`$ y $`f(x)\to b`$ cuando $`x\to0`$. Demostrar que todas las soluciones de esta ecuación tienen el mismo límite finito cuando $`x\to0`$. Hallar ese límite.

**Solución** (para $`x>0`$).
1. **Solución general:** $`y=x^{-a}\left(C+\displaystyle\int_{x_0}^x t^{a-1}f(t)\,dt\right)`$, donde ahora $`x^{-a}=x^{|a|}\to0`$.
2. **Separamos $`\dfrac ba`$:** $`\displaystyle\int_{x_0}^x t^{a-1}b\,dt=\frac ba(x^a-x_0^a)`$, así que $`y=\dfrac ba+x^{-a}C'+x^{-a}\displaystyle\int_{x_0}^x t^{a-1}\bigl(f(t)-b\bigr)dt`$ con una constante $`C'`$.
3. **Estimación:** $`x^{-a}C'\to0`$. Dado $`\varepsilon>0`$, elegimos $`x_0`$ tal que $`|f-b|<\varepsilon`$ en $`(0,x_0)`$; entonces $`\left|x^{-a}\displaystyle\int_x^{x_0}t^{a-1}(f-b)\,dt\right|\le\varepsilon\,x^{-a}\dfrac{x^{a}-x_0^{a}}{|a|}\le\dfrac{\varepsilon}{|a|}`$.
4. **Conclusión:** $`\varlimsup|y-\tfrac ba|\le\dfrac{\varepsilon}{|a|}`$ para todo $`\varepsilon`$, es decir, $`y\to\dfrac ba`$ para todas las soluciones.

**Respuesta:** todas las soluciones tienden a $`\dfrac ba`$ cuando $`x\to0`$.

**Comprobación.** Ejemplo $`f=b+x`$: $`y=Cx^{-a}+\dfrac ba+\dfrac{x}{a+1}`$ es solución para todo $`C`$ (sympy), y para $`a<0`$, $`y\to\dfrac ba`$. ✓

## Problema 181

**Enunciado.** Demostrar que la ecuación $`\dfrac{dx}{dt}+x=f(t)`$, donde $`|f(t)|\le M`$ para $`-\infty<t<+\infty`$, tiene una sola solución acotada en $`-\infty<t<+\infty`$. Hallar esa solución. Demostrar que es periódica si la función $`f(t)`$ es periódica.

**Solución.**
1. **Solución general:** $`x(t)=e^{-t}\left(C+\displaystyle\int_0^t e^{s}f(s)\,ds\right)`$.
2. **Candidata:** $`x_*(t)=\displaystyle\int_{-\infty}^{t}e^{-(t-s)}f(s)\,ds=\int_0^{\infty}e^{-u}f(t-u)\,du`$; la integral converge y $`|x_*|\le M\displaystyle\int_0^\infty e^{-u}du=M`$.
3. **Es solución:** $`x_*=e^{-t}\displaystyle\int_{-\infty}^t e^sf(s)\,ds`$, $`x_*'=-x_*+f(t)`$.
4. **Unicidad:** la diferencia de dos soluciones es $`Ce^{-t}`$, que no está acotada cuando $`t\to-\infty`$ si $`C\neq0`$.
5. **Periodicidad:** si $`f(t+T)=f(t)`$, entonces $`x_*(t+T)=\displaystyle\int_0^\infty e^{-u}f(t+T-u)\,du=x_*(t)`$.

**Respuesta:** $`x(t)=\displaystyle\int_{-\infty}^{t}e^{s-t}f(s)\,ds`$; si $`f`$ es periódica, la solución es periódica con el mismo periodo.

**Comprobación.** La sustitución en la ecuación da una identidad (sympy, con $`f`$ arbitraria). Ejemplo $`f=\cos t`$: $`x_*=\dfrac{\cos t+\sin t}{2}`$, una solución acotada y periódica. ✓

## Problema 182

**Enunciado.** Demostrar que solo una solución de la ecuación $`xy'-(2x^2+1)\,y=x^2`$ tiende a un límite finito cuando $`x\to+\infty`$, y hallar ese límite. Expresar esa solución mediante una integral.

**Solución.**
1. **Tipo:** lineal, $`y'-\left(2x+\dfrac1x\right)y=x`$.
2. **Homogénea:** $`\ln|y|=x^2+\ln|x|`$, $`y=Cxe^{x^2}`$.
3. **Variación:** $`C'xe^{x^2}=x`$, $`C'=e^{-x^2}`$, así que $`y=xe^{x^2}\left(C-\displaystyle\int_x^{+\infty}e^{-t^2}dt\right)`$.
4. **Un límite finito** solo es posible para $`C=0`$: en otro caso $`y\sim Cxe^{x^2}\to\infty`$.
5. **Límite** para $`C=0`$: $`\displaystyle\int_x^{+\infty}e^{-t^2}dt\sim\frac{e^{-x^2}}{2x}`$ (regla de L'Hôpital), así que $`y\to-\dfrac12`$.

**Respuesta:** $`y=-xe^{x^2}\displaystyle\int_x^{+\infty}e^{-t^2}\,dt`$; el límite es $`-\dfrac12`$.

**Comprobación.** La sustitución en la ecuación da una identidad, y $`\lim\limits_{x\to+\infty}\left(-xe^{x^2}\dfrac{\sqrt\pi}{2}\operatorname{erfc}x\right)=-\dfrac12`$ (sympy). ✓

## Problema 183

**Enunciado.** Hallar la solución periódica de la ecuación $`y'=2y\cos^2x-\sin x`$.

**Solución.**
1. **Tipo:** lineal, $`y'-p(x)\,y=-\sin x`$, $`p=2\cos^2x=1+\cos2x`$, $`P(x)=\displaystyle\int_0^x p=x+\dfrac{\sin2x}{2}`$.
2. **Solución general:** $`y=e^{P(x)}\left(C-\displaystyle\int_0^x \sin t\,e^{-P(t)}dt\right)`$. Como $`e^{P(x)}\to\infty`$ cuando $`x\to+\infty`$, solo puede estar acotada la solución con $`C=\displaystyle\int_0^{\infty}\sin t\,e^{-P(t)}dt`$ ([paso 3](<Filippov — teoría.md#condiciones-dadas-por-límites-o-acotación>)):
```math
y_*(x)=\int_x^{+\infty}e^{\,x-t+\frac{\sin2x-\sin2t}{2}}\sin t\,dt.
```
3. **Periodicidad:** $`P(t+2\pi)=P(t)+2\pi`$; el cambio $`t=s+2\pi`$ muestra que $`y_*(x+2\pi)=y_*(x)`$. Dividiendo la integral en trozos de longitud $`2\pi`$ se obtiene además una forma en un solo periodo: $`y_*(x)=\dfrac{1}{1-e^{-2\pi}}\displaystyle\int_x^{x+2\pi}e^{\,x-t+\frac{\sin2x-\sin2t}{2}}\sin t\,dt`$.
4. **Unicidad:** cualquier otra solución difiere en $`Ce^{P(x)}`$ con $`C\neq0`$, que no está acotado y, por tanto, no es periódico.

**Respuesta:** $`y=\displaystyle\int_x^{+\infty}e^{\,x-t+\frac{\sin2x-\sin2t}{2}}\sin t\,dt`$: la única solución periódica (de periodo $`2\pi`$).

**Comprobación.** Ambas fórmulas, con el límite infinito y en un solo periodo, están comprobadas con sympy por sustitución en la ecuación. ✓

## Problema 184

**Enunciado.** En la ecuación $`\dfrac{dx}{dt}+a(t)\,x=f(t)`$ sean $`a(t)\ge c>0`$ y $`f(t)\to0`$ cuando $`t\to+\infty`$. Demostrar que toda solución de esta ecuación tiende a cero cuando $`t\to+\infty`$.

**Solución.**
1. **Fórmula:** con $`A(t)=\displaystyle\int_{t_0}^t a(s)\,ds`$ la solución es $`x(t)=e^{-A(t)}\left(x(t_0)+\displaystyle\int_{t_0}^t e^{A(s)}f(s)\,ds\right)`$, y $`A(t)-A(s)\ge c\,(t-s)`$.
2. **Primer término:** $`|e^{-A(t)}x(t_0)|\le|x(t_0)|e^{-c(t-t_0)}\to0`$.
3. **La integral:** dado $`\varepsilon>0`$, elegimos $`T`$ tal que $`|f(s)|<\varepsilon c`$ para $`s\ge T`$. Entonces $`e^{-A(t)}\displaystyle\int_{t_0}^{T}e^{A(s)}f(s)\,ds\to0`$ (una constante por $`e^{-A(t)}`$), y
```math
\left|\int_T^t e^{A(s)-A(t)}f(s)\,ds\right|\le\varepsilon c\int_T^t e^{-c(t-s)}\,ds\le\varepsilon.
```
4. **Conclusión:** $`\varlimsup|x(t)|\le\varepsilon`$ para todo $`\varepsilon>0`$, es decir, $`x(t)\to0`$.

**Respuesta:** demostrado.

**Comprobación.** Ejemplo $`a=2+\sin t\ge1`$, $`f=\dfrac{2+\sin t}{t+1}-\dfrac{1}{(t+1)^2}\to0`$: las soluciones $`x=Ce^{\cos t-2t}+\dfrac1{t+1}\to0`$ (comprobado con sympy). ✓
