---
id: filippov-04
type: filippov
status: checked-with-sympy
tags:
- filippov
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Filippov §4 — Ecuaciones homogéneas

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Filippov/Filippov §4 — Ecuaciones homogéneas.md`](<../../../diffeq/es/Filippov/Filippov §4 — Ecuaciones homogéneas.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/Филиппов/Филиппов §4 — Однородные уравнения.md>) · [EN](<../../en/Filippov/Filippov §4 — Homogeneous equations.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — libro de problemas de A. F. Filippov**
>
> Problemas 101–135 del § 4 de «Problemas de ecuaciones diferenciales» de A. F. Filippov. Los pasos de las soluciones enlazan con la [teoría breve](<Filippov — teoría.md>); cada respuesta está comprobada con sympy (`python3 scripts/check_solutions.py`).

Navegación: [índice](<Filippov — índice.md>) · [teoría](<Filippov — teoría.md>) · anterior: [§2](<Filippov §2 — Ecuaciones de variables separables.md>) · siguiente: [§5](<Filippov §5 — Ecuaciones lineales de primer orden.md>)

**Resolver las ecuaciones 101–129.** En los problemas 101–112 las ecuaciones son [homogéneas](<Filippov — teoría.md#ecuaciones-homogéneas>) (cambio $`y=ux`$), en los 113–120 se [reducen a homogéneas](<Filippov — teoría.md#ecuaciones-reducibles-a-homogéneas>) mediante una traslación o un cambio, y en los 121–129 son [homogéneas generalizadas](<Filippov — teoría.md#ecuaciones-homogéneas-generalizadas>) (cambio $`y=z^m`$).

## Problema 101

**Enunciado.** $`(x+2y)\,dx-x\,dy=0`$.

**Solución.**
1. **Tipo.** $`M=x+2y`$ y $`N=-x`$ son funciones homogéneas de grado uno: [ecuación homogénea](<Filippov — teoría.md#ecuaciones-homogéneas>), $`y'=1+\dfrac{2y}{x}`$.
2. **Cambio** $`y=ux`$: $`u+xu'=1+2u`$, es decir, $`xu'=1+u`$.
3. **Separamos:** $`u=-1`$ da la solución $`y=-x`$; en otro caso $`\dfrac{du}{1+u}=\dfrac{dx}{x}`$, $`1+u=Cx`$.
4. **Volvemos a $`y`$:** $`y=Cx^2-x`$; la solución $`y=-x`$ está incluida para $`C=0`$. La recta $`x=0`$ es una curva integral ($`dx=0`$ y $`-x\,dy=0`$).

**Respuesta:** $`y=Cx^2-x`$; $`x=0`$.

**Comprobación.** $`y'=2Cx-1`$; $`x+2y-xy'=x+2Cx^2-2x-2Cx^2+x=0`$. ✓

## Problema 102

**Enunciado.** $`(x-y)\,dx+(x+y)\,dy=0`$.

**Solución.**
1. **Tipo:** homogénea, $`y'=\dfrac{y-x}{x+y}=\dfrac{u-1}{1+u}`$.
2. **Cambio** $`y=ux`$: $`xu'=\dfrac{u-1}{1+u}-u=-\dfrac{1+u^2}{1+u}`$.
3. **Separamos:** $`\dfrac{(1+u)\,du}{1+u^2}=-\dfrac{dx}{x}`$, $`\operatorname{arctg}u+\dfrac12\ln(1+u^2)=-\ln|x|+c`$.
4. **Volvemos a $`y`$:** $`\operatorname{arctg}\dfrac yx+\dfrac12\ln\dfrac{x^2+y^2}{x^2}+\ln|x|=c`$, es decir, $`\operatorname{arctg}\dfrac yx+\ln\sqrt{x^2+y^2}=C`$. En coordenadas polares $`\varphi+\ln r=C`$: espirales logarítmicas.
5. **No se pierde nada:** $`1+u^2\neq0`$, y la recta $`x=0`$ no es solución.

**Respuesta:** $`\operatorname{arctg}\dfrac yx+\ln\sqrt{x^2+y^2}=C`$.

**Comprobación.** $`d\left(\operatorname{arctg}\dfrac yx+\ln\sqrt{x^2+y^2}\right)=\dfrac{x\,dy-y\,dx+x\,dx+y\,dy}{x^2+y^2}=\dfrac{(x-y)\,dx+(x+y)\,dy}{x^2+y^2}=0`$. ✓

## Problema 103

**Enunciado.** $`(y^2-2xy)\,dx+x^2\,dy=0`$.

**Solución.**
1. **Tipo:** homogénea, $`y'=\dfrac{2xy-y^2}{x^2}=2u-u^2`$.
2. **Cambio** $`y=ux`$: $`xu'=u-u^2`$.
3. **Soluciones constantes:** $`u=0`$ y $`u=1`$, es decir, $`y=0`$ e $`y=x`$.
4. **Separamos:** $`\dfrac{du}{u(1-u)}=\dfrac{dx}{x}`$, $`\ln\left|\dfrac{u}{1-u}\right|=\ln|x|+c`$, $`\dfrac{u}{1-u}=Cx`$, de donde $`y=\dfrac{x^2}{x+C}`$.
5. **Soluciones perdidas:** $`y=x`$ está incluida para $`C=0`$, $`y=0`$ aparte; la recta $`x=0`$ es una curva integral.

**Respuesta:** $`y=\dfrac{x^2}{x+C}`$; $`y=0`$; $`x=0`$.

**Comprobación.** $`y'=\dfrac{x^2+2Cx}{(x+C)^2}`$, $`y^2-2xy=-\dfrac{x^4+2Cx^3}{(x+C)^2}=-x^2y'`$. ✓ La misma ecuación: [prueba 1, variante 3, ejercicio 2](<../Pruebas/Prueba 1 — variante 3.md#ejercicio-2>).

## Problema 104

**Enunciado.** $`2x^3y'=y(2x^2-y^2)`$.

**Solución.**
1. **Tipo:** homogénea, $`y'=\dfrac yx-\dfrac{y^3}{2x^3}=u-\dfrac{u^3}{2}`$.
2. **Cambio** $`y=ux`$: $`xu'=-\dfrac{u^3}{2}`$; $`u=0`$ da la solución $`y=0`$.
3. **Separamos:** $`-\dfrac{2\,du}{u^3}=\dfrac{dx}{x}`$, $`\dfrac{1}{u^2}=\ln|x|+C`$.
4. **Volvemos a $`y`$:** $`x^2=y^2(\ln|x|+C)`$. La recta $`x=0`$ es una curva integral ($`dx=0`$, $`2x^3\,dy=0`$).

**Respuesta:** $`x^2=y^2(\ln|x|+C)`$; $`y=0`$; $`x=0`$.

**Comprobación.** Sean $`L=\ln|x|+C`$, $`y^2=\dfrac{x^2}{L}`$. Entonces $`2yy'=\dfrac{2x}{L}-\dfrac{x}{L^2}`$, y con $`\dfrac1L=\dfrac{y^2}{x^2}`$ resulta $`y'=\dfrac yx-\dfrac{y^3}{2x^3}`$, es decir, $`2x^3y'=y(2x^2-y^2)`$. ✓

## Problema 105

**Enunciado.** $`y^2+x^2y'=xyy'`$.

**Solución.**
1. **Tipo:** $`y'(x^2-xy)=-y^2`$, $`y'=\dfrac{y^2}{xy-x^2}=\dfrac{u^2}{u-1}`$: homogénea.
2. **Cambio** $`y=ux`$: $`xu'=\dfrac{u^2}{u-1}-u=\dfrac{u}{u-1}`$; $`u=0`$ da la solución $`y=0`$.
3. **Separamos:** $`\dfrac{(u-1)\,du}{u}=\dfrac{dx}{x}`$, $`u-\ln|u|=\ln|x|+c`$, es decir, $`\dfrac yx=\ln|y|+c`$.
4. **Forma explícita:** $`y=Ce^{y/x}`$; $`y=0`$ está incluida para $`C=0`$. La recta $`x=0`$ es una curva integral (en la forma $`y^2\,dx+(x^2-xy)\,dy=0`$).

**Respuesta:** $`y=Ce^{y/x}`$; $`x=0`$.

**Comprobación.** Para $`U=\ln|y|-\dfrac yx`$: $`U'_x=\dfrac{y}{x^2}`$, $`U'_y=\dfrac1y-\dfrac1x`$; $`y^2U'_y-(x^2-xy)U'_x=y-\dfrac{y^2}{x}-y+\dfrac{y^2}{x}=0`$. ✓

## Problema 106

**Enunciado.** $`(x^2+y^2)\,y'=2xy`$.

**Solución.**
1. **Tipo:** homogénea, $`y'=\dfrac{2u}{1+u^2}`$.
2. **Cambio** $`y=ux`$: $`xu'=\dfrac{2u}{1+u^2}-u=\dfrac{u(1-u^2)}{1+u^2}`$.
3. **Soluciones constantes:** $`u=0`$, $`u=\pm1`$, es decir, $`y=0`$, $`y=\pm x`$.
4. **Separamos:** $`\dfrac{(1+u^2)\,du}{u(1-u)(1+u)}=\dfrac{dx}{x}`$; la descomposición $`\dfrac1u+\dfrac{1}{1-u}-\dfrac{1}{1+u}`$ da $`\ln\left|\dfrac{u}{1-u^2}\right|=\ln|x|+c`$, $`\dfrac{u}{1-u^2}=Cx`$, es decir, $`y=C(x^2-y^2)`$.
5. **Renombramos la constante:** $`x^2-y^2=Cy`$; las soluciones $`y=\pm x`$ están incluidas para $`C=0`$, $`y=0`$ aparte.

**Respuesta:** $`x^2-y^2=Cy`$; $`y=0`$.

**Comprobación.** Derivamos $`x^2-y^2=Cy`$ y sustituimos $`C=\dfrac{x^2-y^2}{y}`$: $`2x=(2y+C)\,y'=\dfrac{x^2+y^2}{y}\,y'`$, es decir, $`(x^2+y^2)\,y'=2xy`$. ✓

## Problema 107

**Enunciado.** $`xy'-y=x\operatorname{tg}\dfrac yx`$.

**Solución.**
1. **Tipo:** homogénea, $`y'=u+\operatorname{tg}u`$.
2. **Cambio** $`y=ux`$: $`xu'=\operatorname{tg}u`$; $`\operatorname{tg}u=0`$ da las soluciones $`y=\pi nx`$.
3. **Separamos:** $`\operatorname{ctg}u\,du=\dfrac{dx}{x}`$, $`\ln|\sin u|=\ln|x|+c`$, $`\sin u=Cx`$; las soluciones $`y=\pi nx`$ están incluidas para $`C=0`$.

**Respuesta:** $`\sin\dfrac yx=Cx`$.

**Comprobación.** $`y=x\arcsin(Cx)`$: $`xy'-y=\dfrac{Cx^2}{\sqrt{1-C^2x^2}}`$, y $`x\operatorname{tg}\dfrac yx=x\operatorname{tg}\arcsin(Cx)=\dfrac{Cx^2}{\sqrt{1-C^2x^2}}`$. ✓ La misma ecuación: [guía de recuperación de la prueba 1, ejemplo 2.1](<../Pruebas/Prueba 1 — preparación para la recuperación.md#ejemplo-21>).

## Problema 108

**Enunciado.** $`xy'=y-xe^{y/x}`$.

**Solución.**
1. **Tipo:** homogénea, $`y'=u-e^{u}`$.
2. **Cambio** $`y=ux`$: $`xu'=-e^{u}`$; no hay soluciones constantes ($`e^u\neq0`$).
3. **Separamos:** $`e^{-u}\,du=-\dfrac{dx}{x}`$, $`-e^{-u}=-\ln|x|+c`$, $`e^{-u}=\ln|x|+C`$.
4. **Forma explícita:** $`u=-\ln(\ln|x|+C)`$, $`y=-x\ln(\ln|x|+C)`$.

**Respuesta:** $`y=-x\ln\left(\ln|x|+C\right)`$.

**Comprobación.** $`y'=-\ln(\ln|x|+C)-\dfrac{1}{\ln|x|+C}`$, $`xy'-y=-\dfrac{x}{\ln|x|+C}`$, y $`-xe^{y/x}=-\dfrac{x}{\ln|x|+C}`$. ✓ La misma ecuación: [versión de demostración de la prueba 1, ejercicio 2](<../Pruebas/Prueba 1 — versión de demostración.md#ejercicio-2>).

## Problema 109

**Enunciado.** $`xy'-y=(x+y)\ln\dfrac{x+y}{x}`$.

**Solución.**
1. **Tipo:** homogénea, $`y'=u+(1+u)\ln(1+u)`$, dominio $`1+u>0`$.
2. **Cambio** $`y=ux`$: $`xu'=(1+u)\ln(1+u)`$; $`\ln(1+u)=0`$ da la solución $`u=0`$, es decir, $`y=0`$.
3. **Separamos:** $`\dfrac{du}{(1+u)\ln(1+u)}=\dfrac{dx}{x}`$, $`\ln\left|\ln(1+u)\right|=\ln|x|+c`$, $`\ln(1+u)=Cx`$.
4. **Forma explícita:** $`1+u=e^{Cx}`$, $`y=x\left(e^{Cx}-1\right)`$; $`y=0`$ está incluida para $`C=0`$.

**Respuesta:** $`y=x\left(e^{Cx}-1\right)`$.

**Comprobación.** $`y'=e^{Cx}-1+Cxe^{Cx}`$, $`xy'-y=Cx^2e^{Cx}`$, y $`(x+y)\ln\dfrac{x+y}{x}=xe^{Cx}\cdot Cx`$. ✓

## Problema 110

**Enunciado.** $`xy'=y\cos\ln\dfrac yx`$.

**Solución.**
1. **Tipo:** homogénea, $`y'=u\cos\ln u`$, dominio $`u>0`$.
2. **Cambio** $`y=ux`$: $`xu'=u(\cos\ln u-1)`$; $`\cos\ln u=1`$ da $`\ln u=2\pi n`$, es decir, las soluciones $`y=e^{2\pi n}x`$.
3. **Separamos:** $`\dfrac{du}{u(\cos\ln u-1)}=\dfrac{dx}{x}`$. Con $`v=\ln u`$: $`\dfrac{dv}{\cos v-1}=\dfrac{dx}{x}`$; como $`\cos v-1=-2\sin^2\dfrac v2`$, $`\displaystyle\int\frac{dv}{\cos v-1}=\operatorname{ctg}\frac v2`$.
4. **Integral general:** $`\operatorname{ctg}\left(\dfrac12\ln\dfrac yx\right)=\ln|x|+C`$.

**Respuesta:** $`\operatorname{ctg}\left(\dfrac12\ln\dfrac yx\right)=\ln|x|+C`$; $`y=e^{2\pi n}x`$, $`n\in\mathbb Z`$.

**Comprobación.** Para $`x>0`$ la respuesta da $`v=\ln\dfrac yx=2\operatorname{arcctg}(\ln x+C)`$, $`xv'=-\dfrac{2}{1+(\ln x+C)^2}`$, y $`\cos v-1=\dfrac{\operatorname{ctg}^2(v/2)-1}{\operatorname{ctg}^2(v/2)+1}-1=-\dfrac{2}{1+(\ln x+C)^2}`$; por tanto $`xu'=u\,xv'=u(\cos\ln u-1)`$. ✓

## Problema 111

**Enunciado.** $`(y+\sqrt{xy})\,dx=x\,dy`$.

**Solución.**
1. **Tipo:** homogénea; dominio $`xy\ge0`$.
2. **Para $`x>0`$, $`y\ge0`$:** $`\sqrt{xy}=x\sqrt u`$, $`y'=u+\sqrt u`$, $`xu'=\sqrt u`$; $`u=0`$ da la solución $`y=0`$. Separamos: $`\dfrac{du}{\sqrt u}=\dfrac{dx}{x}`$, $`2\sqrt u=\ln x+C`$, $`y=\dfrac x4(\ln x+C)^2`$ con $`\ln x+C\ge0`$.
3. **Para $`x<0`$, $`y\le0`$:** $`\sqrt{xy}=|x|\sqrt u=-x\sqrt u`$, $`y'=u-\sqrt u`$, $`xu'=-\sqrt u`$, $`2\sqrt u=C-\ln|x|`$, $`y=\dfrac x4\left(C-\ln|x|\right)^2`$ con $`C-\ln|x|\ge0`$.
4. **La recta $`x=0`$** es una curva integral ($`dx=0`$, $`x\,dy=0`$).

**Respuesta:** $`y=\dfrac x4(\ln x+C)^2`$ para $`x>0`$, $`\ln x+C\ge0`$; $`y=\dfrac x4\left(C-\ln|x|\right)^2`$ para $`x<0`$, $`C-\ln|x|\ge0`$; $`y=0`$; $`x=0`$.

**Comprobación.** Para $`x>0`$, $`w=\ln x+C\ge0`$: $`y'=\dfrac{w^2}{4}+\dfrac w2`$, $`xy'-y=\dfrac{xw}{2}=\sqrt{x\cdot\dfrac{xw^2}{4}}=\sqrt{xy}`$. ✓ El caso $`x<0`$ está comprobado con sympy. ✓

## Problema 112

**Enunciado.** $`xy'=\sqrt{x^2-y^2}+y`$.

**Solución.**
1. **Tipo:** homogénea; dominio $`|y|\le|x|`$.
2. **Para $`x>0`$:** $`\sqrt{x^2-y^2}=x\sqrt{1-u^2}`$, $`xu'=\sqrt{1-u^2}`$; $`u=\pm1`$ da las soluciones $`y=\pm x`$. Separamos: $`\dfrac{du}{\sqrt{1-u^2}}=\dfrac{dx}{x}`$, $`\arcsin u=\ln x+C`$.
3. **Para $`x<0`$:** $`\sqrt{x^2-y^2}=-x\sqrt{1-u^2}`$, $`xu'=-\sqrt{1-u^2}`$, $`\arcsin u=C-\ln|x|`$.

**Respuesta:** $`\arcsin\dfrac yx=\ln x+C`$ para $`x>0`$; $`\arcsin\dfrac yx=C-\ln|x|`$ para $`x<0`$; $`y=\pm x`$.

**Comprobación.** $`x>0`$, $`y=x\sin\theta`$, $`\theta=\ln x+C\in\left[-\dfrac\pi2,\dfrac\pi2\right]`$: $`y'=\sin\theta+\cos\theta`$, $`xy'-y=x\cos\theta=\sqrt{x^2-y^2}`$. ✓ $`y=\pm x`$: $`\pm x-0=\pm x`$. ✓

## Problema 113

**Enunciado.** $`(2x-4y+6)\,dx+(x+y-3)\,dy=0`$.

**Solución.**
1. **Tipo:** [reducible a homogénea](<Filippov — teoría.md#ecuaciones-reducibles-a-homogéneas>): las rectas $`2x-4y+6=0`$ y $`x+y-3=0`$ se cortan en el punto $`(1,2)`$.
2. **Traslación** $`x=X+1`$, $`y=Y+2`$: $`(2X-4Y)\,dX+(X+Y)\,dY=0`$, $`Y'=\dfrac{4Y-2X}{X+Y}=\dfrac{4u-2}{1+u}`$.
3. **Cambio** $`Y=uX`$: $`Xu'=\dfrac{4u-2-u-u^2}{1+u}=-\dfrac{(u-1)(u-2)}{1+u}`$; $`u=1`$ y $`u=2`$ son soluciones.
4. **Separamos:** $`\dfrac{(1+u)\,du}{(u-1)(u-2)}=-\dfrac{dX}{X}`$; $`\dfrac{1+u}{(u-1)(u-2)}=-\dfrac{2}{u-1}+\dfrac{3}{u-2}`$, luego $`-2\ln|u-1|+3\ln|u-2|=-\ln|X|+c`$, $`\dfrac{(u-2)^3}{(u-1)^2}=\dfrac CX`$, es decir, $`(Y-2X)^3=C(Y-X)^2`$.
5. **Deshacemos la traslación:** $`Y-2X=y-2x`$, $`Y-X=y-x-1`$. La solución $`u=2`$ ($`y=2x`$) está incluida para $`C=0`$, $`u=1`$ ($`y=x+1`$) aparte.

**Respuesta:** $`(y-2x)^3=C(y-x-1)^2`$; $`y=x+1`$.

**Comprobación.** $`y=x+1`$: $`(2x-4x-4+6)+(x+x+1-3)\cdot1=0`$. ✓ La integral general está comprobada con sympy: $`M\,U'_y-N\,U'_x\equiv0`$ para $`U=\dfrac{(y-2x)^3}{(y-x-1)^2}`$. ✓

## Problema 114

**Enunciado.** $`(2x+y+1)\,dx-(4x+2y-3)\,dy=0`$.

**Solución.**
1. **Tipo:** las rectas $`2x+y+1=0`$ y $`4x+2y-3=0`$ son paralelas, así que hacemos el [cambio](<Filippov — teoría.md#ecuaciones-reducibles-a-homogéneas>) $`z=2x+y`$, $`dy=dz-2\,dx`$.
2. **Sustituimos:** $`(z+1)\,dx-(2z-3)(dz-2\,dx)=0`$, es decir, $`5(z-1)\,dx=(2z-3)\,dz`$; $`z=1`$ da la solución $`2x+y=1`$.
3. **Separamos:** $`5\,dx=\left(2-\dfrac{1}{z-1}\right)dz`$, $`5x=2z-\ln|z-1|+c`$.
4. **Volvemos:** $`5x=4x+2y-\ln|2x+y-1|+c`$, es decir, $`2x+y-1=Ce^{2y-x}`$; $`z=1`$ está incluida para $`C=0`$.

**Respuesta:** $`2x+y-1=Ce^{2y-x}`$.

**Comprobación.** Para $`U=(2x+y-1)e^{x-2y}`$: $`U'_x=(2x+y+1)e^{x-2y}`$, $`U'_y=-(4x+2y-3)e^{x-2y}`$: exactamente $`M`$ y $`N`$ multiplicados por $`e^{x-2y}`$. ✓

## Problema 115

**Enunciado.** $`x-y-1+(y-x+2)\,y'=0`$.

**Solución.**
1. **Tipo:** solo aparece $`x-y`$, así que hacemos el [cambio](<Filippov — teoría.md#reducción-a-variables-separables-mediante-un-cambio>) $`z=x-y`$, $`y'=1-z'`$.
2. **Sustituimos:** $`(z-1)+(2-z)(1-z')=0`$, es decir, $`(2-z)\,z'=1`$.
3. **Separamos:** $`(2-z)\,dz=dx`$, $`-\dfrac{(2-z)^2}{2}=x+c`$, $`(z-2)^2=C-2x`$.
4. **Volvemos:** $`(x-y-2)^2=C-2x`$; no se pierde nada.

**Respuesta:** $`(x-y-2)^2=C-2x`$, es decir, $`y=x-2\pm\sqrt{C-2x}`$.

**Comprobación.** $`y=x-2+\sqrt{C-2x}`$: $`y'=1-\dfrac{1}{\sqrt{C-2x}}`$, $`x-y-1=1-\sqrt{C-2x}`$, $`y-x+2=\sqrt{C-2x}`$, y la suma es $`1-\sqrt{C-2x}+\sqrt{C-2x}-1=0`$. ✓

## Problema 116

**Enunciado.** $`(x+4y)\,y'=2x+3y-5`$.

**Solución.**
1. **Tipo:** las rectas $`x+4y=0`$ y $`2x+3y-5=0`$ se cortan en el punto $`(4,-1)`$.
2. **Traslación** $`x=X+4`$, $`y=Y-1`$: $`Y'=\dfrac{2X+3Y}{X+4Y}=\dfrac{2+3u}{1+4u}`$.
3. **Cambio** $`Y=uX`$: $`Xu'=\dfrac{2+2u-4u^2}{1+4u}=-\dfrac{2(2u+1)(u-1)}{1+4u}`$; $`u=1`$, $`u=-\dfrac12`$ son soluciones.
4. **Separamos:** $`\dfrac{(1+4u)\,du}{(2u+1)(u-1)}=-\dfrac{2\,dX}{X}`$; $`\dfrac{1+4u}{(2u+1)(u-1)}=\dfrac{2/3}{2u+1}+\dfrac{5/3}{u-1}`$, luego $`\dfrac13\ln|2u+1|+\dfrac53\ln|u-1|=-2\ln|X|+c`$, es decir, $`(2u+1)(u-1)^5X^6=C`$, $`(X+2Y)(Y-X)^5=C`$.
5. **Deshacemos la traslación:** $`X+2Y=x+2y-2`$, $`Y-X=y-x+5`$; las soluciones $`u=1`$, $`u=-\dfrac12`$ están incluidas para $`C=0`$.

**Respuesta:** $`(x+2y-2)(y-x+5)^5=C`$.

**Comprobación.** Para $`U=(x+2y-2)(y-x+5)^5`$: $`U'_x=-3(y-x+5)^4(2x+3y-5)`$, $`U'_y=3(y-x+5)^4(x+4y)`$, luego $`dU=3(y-x+5)^4\bigl[(x+4y)\,dy-(2x+3y-5)\,dx\bigr]=0`$ en virtud de la ecuación. ✓

## Problema 117

**Enunciado.** $`(y+2)\,dx=(2x+y-4)\,dy`$.

**Solución.**
1. **Tipo:** las rectas $`y+2=0`$ y $`2x+y-4=0`$ se cortan en el punto $`(3,-2)`$.
2. **Traslación** $`x=X+3`$, $`y=Y-2`$: $`Y\,dX=(2X+Y)\,dY`$.
3. **Conviene $`X(Y)`$:** $`\dfrac{dX}{dY}=\dfrac{2X}{Y}+1`$. Cambio $`X=vY`$: $`Yv'=v+1`$; $`v=-1`$ da la solución $`X=-Y`$.
4. **Separamos:** $`\dfrac{dv}{v+1}=\dfrac{dY}{Y}`$, $`v+1=CY`$, $`X=CY^2-Y`$.
5. **Deshacemos la traslación:** $`x-3=C(y+2)^2-y-2`$, es decir, $`x+y-1=C(y+2)^2`$. Dividimos entre $`Y`$: $`y=-2`$ es solución ($`dy=0`$, $`(y+2)\,dx=0`$).

**Respuesta:** $`x+y-1=C(y+2)^2`$; $`y=-2`$.

**Comprobación.** $`x=C(y+2)^2-y+1`$: $`x'_y=2C(y+2)-1`$, $`(y+2)\,x'_y=2C(y+2)^2-(y+2)=2x+y-4`$. ✓

## Problema 118

**Enunciado.** $`y'=2\left(\dfrac{y+2}{x+y-1}\right)^2`$.

**Solución.**
1. **Tipo:** las rectas $`y+2=0`$ y $`x+y-1=0`$ se cortan en el punto $`(3,-2)`$.
2. **Traslación** $`X=x-3`$, $`Y=y+2`$: $`Y'=2\left(\dfrac{Y}{X+Y}\right)^2=\dfrac{2u^2}{(1+u)^2}`$.
3. **Cambio** $`Y=uX`$: $`Xu'=\dfrac{2u^2-u(1+u)^2}{(1+u)^2}=-\dfrac{u(1+u^2)}{(1+u)^2}`$; $`u=0`$ da la solución $`y=-2`$.
4. **Separamos:** $`\dfrac{(1+u)^2\,du}{u(1+u^2)}=-\dfrac{dX}{X}`$; $`\dfrac{(1+u)^2}{u(1+u^2)}=\dfrac1u+\dfrac{2}{1+u^2}`$, luego $`\ln|u|+2\operatorname{arctg}u=-\ln|X|+c`$, es decir, $`\ln|Y|+2\operatorname{arctg}\dfrac YX=c`$.
5. **Deshacemos la traslación:** $`y+2=C\exp\left(-2\operatorname{arctg}\dfrac{y+2}{x-3}\right)`$; $`y=-2`$ está incluida para $`C=0`$.

**Respuesta:** $`y+2=C\exp\left(-2\operatorname{arctg}\dfrac{y+2}{x-3}\right)`$.

**Comprobación.** Para $`U=\ln|y+2|+2\operatorname{arctg}\dfrac{y+2}{x-3}`$ con $`X=x-3`$, $`Y=y+2`$: $`U'_x=-\dfrac{2Y}{X^2+Y^2}`$, $`U'_y=\dfrac1Y+\dfrac{2X}{X^2+Y^2}=\dfrac{(X+Y)^2}{Y(X^2+Y^2)}`$, y $`-\dfrac{U'_x}{U'_y}=\dfrac{2Y^2}{(X+Y)^2}=y'`$. ✓

## Problema 119

**Enunciado.** $`(y'+1)\ln\dfrac{y+x}{x+3}=\dfrac{y+x}{x+3}`$.

**Solución.**
1. **Cambio:** $`z=x+y`$, $`t=x+3`$; entonces $`z'=y'+1`$, y la ecuación $`z'\ln\dfrac zt=\dfrac zt`$ es [homogénea](<Filippov — teoría.md#ecuaciones-homogéneas>) en $`z(t)`$.
2. **Cambio** $`z=ut`$: $`u+tu'=\dfrac{u}{\ln u}`$, es decir, $`tu'=\dfrac{u(1-\ln u)}{\ln u}`$.
3. **Solución constante** $`\ln u=1`$: $`z=et`$, es decir, $`y=(e-1)x+3e`$. (Para $`u=1`$ la ecuación da $`0=1`$: ninguna solución pasa por esos puntos.)
4. **Separamos:** $`\dfrac{\ln u\,du}{u(1-\ln u)}=\dfrac{dt}{t}`$; con $`w=\ln u`$: $`\dfrac{w\,dw}{1-w}=\dfrac{dt}{t}`$, $`-w-\ln|1-w|=\ln|t|+c`$, es decir, $`ut\,(1-\ln u)=C`$.
5. **Volvemos:** $`ut=z=x+y`$, así que $`(x+y)\left(1-\ln\dfrac{x+y}{x+3}\right)=C`$; la solución del paso 3 está incluida para $`C=0`$.

**Respuesta:** $`(x+y)\left(1-\ln\dfrac{x+y}{x+3}\right)=C`$.

**Comprobación.** Sea $`L=\ln\dfrac{x+y}{x+3}`$. Derivamos la respuesta: $`(1+y')(1-L)-(x+y)\left(\dfrac{1+y'}{x+y}-\dfrac{1}{x+3}\right)=0`$, es decir, $`-(1+y')L+\dfrac{x+y}{x+3}=0`$, que es la ecuación. ✓

## Problema 120

**Enunciado.** $`y'=\dfrac{y+2}{x+1}+\operatorname{tg}\dfrac{y-2x}{x+1}`$.

**Solución.**
1. **Traslación** $`x=X-1`$, $`y=Y-2`$: $`\dfrac{y+2}{x+1}=\dfrac YX`$, $`y-2x=Y-2X`$, así que $`Y'=\dfrac YX+\operatorname{tg}\left(\dfrac YX-2\right)`$: homogénea.
2. **Cambio** $`Y=uX`$: $`Xu'=\operatorname{tg}(u-2)`$; $`\operatorname{tg}(u-2)=0`$ da las soluciones $`u=2+\pi n`$.
3. **Separamos:** $`\operatorname{ctg}(u-2)\,du=\dfrac{dX}{X}`$, $`\ln|\sin(u-2)|=\ln|X|+c`$, $`\sin(u-2)=CX`$.
4. **Volvemos:** $`u-2=\dfrac{y-2x}{x+1}`$, así que $`\sin\dfrac{y-2x}{x+1}=C(x+1)`$; las soluciones del paso 2 están incluidas para $`C=0`$.

**Respuesta:** $`\sin\dfrac{y-2x}{x+1}=C(x+1)`$.

**Comprobación.** $`y=2x+(x+1)\arcsin(C(x+1))`$: $`y'=2+\arcsin(C(x+1))+\operatorname{tg}\arcsin(C(x+1))`$, y $`\dfrac{y+2}{x+1}=2+\arcsin(C(x+1))`$. ✓

## Problema 121

**Enunciado.** $`x^3(y'-x)=y^2`$.

**Solución.**
1. **Dimensiones** ([homogéneas generalizadas](<Filippov — teoría.md#ecuaciones-homogéneas-generalizadas>)): $`x^3y'`$ tiene dimensión $`3+m-1`$, $`x^4`$ tiene $`4`$, $`y^2`$ tiene $`2m`$. Todas coinciden para $`m=2`$.
2. **Cambio** $`y=ux^2`$, $`y'=u'x^2+2ux`$: $`x^3(u'x^2+2ux-x)=u^2x^4`$, es decir, $`xu'=u^2-2u+1=(u-1)^2`$.
3. **Solución constante** $`u=1`$: $`y=x^2`$.
4. **Separamos:** $`\dfrac{du}{(u-1)^2}=\dfrac{dx}{x}`$, $`-\dfrac{1}{u-1}=\ln|x|+C`$, $`u=1-\dfrac{1}{\ln|x|+C}`$.

**Respuesta:** $`y=x^2-\dfrac{x^2}{\ln|x|+C}`$; $`y=x^2`$.

**Comprobación.** $`y=x^2`$: $`x^3(2x-x)=x^4=y^2`$. ✓ General: con $`L=\ln|x|+C`$, $`y'=2x-\dfrac{2x}{L}+\dfrac{x}{L^2}`$, $`x^3(y'-x)=x^4\left(1-\dfrac2L+\dfrac1{L^2}\right)=x^4\left(1-\dfrac1L\right)^2=y^2`$. ✓

## Problema 122

**Enunciado.** $`2x^2y'=y^3+xy`$.

**Solución.**
1. **Dimensiones:** $`x^2y'`$ tiene $`m+1`$, $`y^3`$ tiene $`3m`$, $`xy`$ tiene $`m+1`$; la igualdad $`m+1=3m`$ da $`m=\dfrac12`$.
2. **Cambio** para $`x>0`$: $`y=u\sqrt x`$, $`y'=u'\sqrt x+\dfrac{u}{2\sqrt x}`$: $`2x^{5/2}u'+x^{3/2}u=x^{3/2}(u^3+u)`$, es decir, $`2xu'=u^3`$; $`u=0`$ da la solución $`y=0`$.
3. **Separamos:** $`\dfrac{2\,du}{u^3}=\dfrac{dx}{x}`$, $`-\dfrac1{u^2}=\ln|x|-C`$, es decir, $`u^2=\dfrac1{C-\ln|x|}`$, $`y^2=\dfrac{x}{C-\ln|x|}`$.
4. **Para $`x<0`$** el cambio $`y=u\sqrt{-x}`$ da la misma respuesta. La recta $`x=0`$ es una curva integral.

**Respuesta:** $`y^2=\dfrac{x}{C-\ln|x|}`$; $`y=0`$; $`x=0`$.

**Comprobación.** Sean $`L=C-\ln|x|`$, $`y^2=\dfrac xL`$: $`2yy'=\dfrac{L+1}{L^2}`$, $`2x^2y'=\dfrac{x^2(L+1)}{yL^2}`$, mientras que $`y^3+xy=y\left(\dfrac xL+x\right)=\dfrac{xy(L+1)}{L}`$; son iguales porque $`\dfrac{x}{L}=y^2`$. ✓

## Problema 123

**Enunciado.** $`2x\,dy+(x^2y^4+1)\,y\,dx=0`$.

**Solución.**
1. **Dimensiones:** $`x\,dy`$ tiene $`1+m`$, $`x^2y^5\,dx`$ tiene $`3+5m`$, $`y\,dx`$ tiene $`m+1`$; la igualdad $`1+m=3+5m`$ da $`m=-\dfrac12`$.
2. **Cambio** para $`x>0`$: $`y=\dfrac{u}{\sqrt x}`$, $`y'=\dfrac{u'}{\sqrt x}-\dfrac{u}{2x^{3/2}}`$; sustituyendo en $`2xy'+x^2y^5+y=0`$ resulta $`2xu'=-u^5`$; $`u=0`$ da la solución $`y=0`$.
3. **Separamos:** $`\dfrac{2\,du}{u^5}=-\dfrac{dx}{x}`$, $`\dfrac{1}{2u^4}=\ln|x|+c`$, es decir, $`\dfrac{1}{u^4}=2\ln|x|+C`$.
4. **Volvemos:** $`u^4=x^2y^4`$, así que $`x^2y^4(2\ln|x|+C)=1`$. La recta $`x=0`$ es una curva integral.

Esta ecuación es además una [ecuación de Bernoulli](<Filippov — teoría.md#ecuación-de-bernoulli>) $`2xy'+y=-x^2y^5`$.

**Respuesta:** $`x^2y^4\left(2\ln|x|+C\right)=1`$; $`y=0`$; $`x=0`$.

**Comprobación.** Sean $`L=2\ln|x|+C`$, $`y^4=\dfrac{1}{x^2L}`$: $`4y^3y'=-\dfrac{2}{x^3L}\left(1+\dfrac1L\right)`$, de donde $`2xy'=-\dfrac{y^4}{y^3}\left(1+\dfrac1L\right)=-y-\dfrac yL=-y-x^2y^5`$ (porque $`\dfrac1L=x^2y^4`$), es decir, $`2xy'+(x^2y^4+1)y=0`$. ✓

## Problema 124

**Enunciado.** $`y\,dx+x(2xy+1)\,dy=0`$.

**Solución.**
1. **Dimensiones:** $`y\,dx`$ tiene $`m+1`$, $`x^2y\,dy`$ tiene $`2m+2`$, $`x\,dy`$ tiene $`m+1`$; la igualdad $`m+1=2m+2`$ da $`m=-1`$.
2. **Cambio** $`y=\dfrac ux`$ (es decir, $`u=xy`$), $`y'=\dfrac{u'}{x}-\dfrac{u}{x^2}`$: $`\dfrac ux+(2u+1)\left(u'-\dfrac ux\right)=0`$, es decir, $`(2u+1)\,xu'=2u^2`$.
3. **Solución constante** $`u=0`$: $`xy=0`$, es decir, $`y=0`$ y $`x=0`$.
4. **Separamos:** $`\dfrac{(2u+1)\,du}{2u^2}=\dfrac{dx}{x}`$, $`\ln|u|-\dfrac{1}{2u}=\ln|x|+c`$, es decir, $`\ln|y|-\dfrac{1}{2xy}=C`$.

**Respuesta:** $`\ln|y|-\dfrac{1}{2xy}=C`$; $`y=0`$; $`x=0`$.

**Comprobación.** Para $`U=\ln|y|-\dfrac{1}{2xy}`$: $`U'_x=\dfrac{1}{2x^2y}`$, $`U'_y=\dfrac1y+\dfrac{1}{2xy^2}`$; $`y\,U'_y-x(2xy+1)\,U'_x=1+\dfrac{1}{2xy}-\dfrac{2xy+1}{2xy}=0`$. ✓

## Problema 125

**Enunciado.** $`2y'+x=4\sqrt y`$.

**Solución.**
1. **Dimensiones:** $`y'`$ tiene $`m-1`$, $`x`$ tiene $`1`$, $`\sqrt y`$ tiene $`\dfrac m2`$; todas coinciden para $`m=2`$.
2. **Cambio** $`y=z^2`$ ($`z=\sqrt y\ge0`$): $`4zz'+x=4z`$, es decir, $`z'=1-\dfrac{x}{4z}`$: homogénea.
3. **Cambio** $`z=vx`$: $`xv'=1-v-\dfrac{1}{4v}=-\dfrac{(2v-1)^2}{4v}`$; $`v=\dfrac12`$ da la solución $`z=\dfrac x2`$, es decir, $`y=\dfrac{x^2}{4}`$ para $`x\ge0`$.
4. **Separamos:** $`\dfrac{4v\,dv}{(2v-1)^2}=-\dfrac{dx}{x}`$; $`\dfrac{4v}{(2v-1)^2}=\dfrac{2}{2v-1}+\dfrac{2}{(2v-1)^2}`$, luego $`\ln|2v-1|-\dfrac{1}{2v-1}=-\ln|x|+c`$, es decir, $`\ln|2z-x|-\dfrac{x}{2z-x}=c`$.

Aquí $`\alpha=1`$, $`\beta=\dfrac12`$ en la notación del problema 133, y $`m=\alpha+1=2`$.

**Respuesta:** $`\ln\left|2\sqrt y-x\right|-\dfrac{x}{2\sqrt y-x}=C`$; $`y=\dfrac{x^2}{4}`$, $`x\ge0`$.

**Comprobación.** $`y=\dfrac{x^2}{4}`$, $`x\ge0`$: $`2\cdot\dfrac x2+x=2x=4\cdot\dfrac x2`$. ✓ Para $`U=\ln|w|-\dfrac xw`$, $`w=2\sqrt y-x`$: $`U'_x=-\dfrac{2w+x}{w^2}`$, $`U'_y=\dfrac{2}{w^2}`$, y $`(x-4\sqrt y)\,U'_y-2\,U'_x=\dfrac{2x-8\sqrt y+4w+2x}{w^2}=0`$. ✓

## Problema 126

**Enunciado.** $`y'=y^2-\dfrac{2}{x^2}`$.

**Solución.**
1. **Dimensiones:** $`y'`$ tiene $`m-1`$, $`y^2`$ tiene $`2m`$, $`\dfrac{1}{x^2}`$ tiene $`-2`$; todas coinciden para $`m=-1`$.
2. **Cambio** $`y=\dfrac ux`$: $`\dfrac{u'}{x}-\dfrac{u}{x^2}=\dfrac{u^2-2}{x^2}`$, es decir, $`xu'=u^2+u-2=(u+2)(u-1)`$.
3. **Soluciones constantes:** $`u=1`$, $`u=-2`$, es decir, $`y=\dfrac1x`$, $`y=-\dfrac2x`$.
4. **Separamos:** $`\dfrac{du}{(u+2)(u-1)}=\dfrac{dx}{x}`$, $`\dfrac13\ln\left|\dfrac{u-1}{u+2}\right|=\ln|x|+c`$, $`\dfrac{u-1}{u+2}=Cx^3`$, $`u=\dfrac{1+2Cx^3}{1-Cx^3}`$.
5. **Soluciones perdidas:** $`y=\dfrac1x`$ está incluida para $`C=0`$, $`y=-\dfrac2x`$ aparte.

Es también una [ecuación de Riccati](<Filippov — teoría.md#ecuación-de-riccati>) con la solución particular $`y=\dfrac1x`$; aquí $`\alpha=-2`$, $`\beta=2`$ (problema 133), $`m=\alpha+1=-1`$.

**Respuesta:** $`y=\dfrac{1+2Cx^3}{x(1-Cx^3)}`$; $`y=-\dfrac2x`$.

**Comprobación.** $`y=-\dfrac2x`$: $`\dfrac{2}{x^2}=\dfrac{4}{x^2}-\dfrac{2}{x^2}`$. ✓ La solución general está comprobada con sympy por sustitución. ✓

## Problema 127

**Enunciado.** $`2xy'+y=y^2\sqrt{x-x^2y^2}`$.

**Solución.**
1. **Dimensiones:** bajo la raíz $`x`$ y $`x^2y^2`$ deben tener la misma dimensión: $`1=2+2m`$, $`m=-\dfrac12`$ (entonces los demás términos también concuerdan).
2. **Cambio** para $`x>0`$: $`y=\dfrac{u}{\sqrt x}`$; entonces $`x-x^2y^2=x(1-u^2)`$ y la ecuación queda $`2xu'=u^2\sqrt{1-u^2}`$.
3. **Soluciones constantes:** $`u=0`$ y $`u=\pm1`$, es decir, $`y=0`$ e $`y=\pm\dfrac{1}{\sqrt x}`$.
4. **Separamos:** $`\dfrac{2\,du}{u^2\sqrt{1-u^2}}=\dfrac{dx}{x}`$; como $`\displaystyle\int\frac{du}{u^2\sqrt{1-u^2}}=-\frac{\sqrt{1-u^2}}{u}`$, resulta $`\dfrac{2\sqrt{1-u^2}}{u}=C-\ln x`$.
5. **Volvemos** ($`u=y\sqrt x`$): $`2\sqrt{1-xy^2}=y\sqrt x\,(C-\ln x)`$.

**Respuesta:** $`2\sqrt{1-xy^2}=y\sqrt x\,(C-\ln x)`$; $`y=0`$; $`y=\pm\dfrac1{\sqrt x}`$.

**Comprobación.** $`y=\dfrac1{\sqrt x}`$: $`2x\cdot\left(-\dfrac{1}{2x^{3/2}}\right)+\dfrac1{\sqrt x}=0`$ y $`\sqrt{x-x}=0`$. ✓ La integral general da $`y=\dfrac{2}{\sqrt{x\left(4+(C-\ln x)^2\right)}}`$, comprobada con sympy por sustitución. ✓

## Problema 128

**Enunciado.** $`\dfrac23xyy'=\sqrt{x^6-y^4}+y^2`$.

**Solución.**
1. **Dimensiones:** bajo la raíz $`6=4m`$, $`m=\dfrac32`$; conviene tomar $`w=y^2`$ (dimensión $`3`$): $`\dfrac{2}{3}xyy'=\dfrac13xw'`$, y la ecuación $`\dfrac13xw'=\sqrt{x^6-w^2}+w`$ es homogénea de grado $`3`$.
2. **Cambio** $`w=vx^3`$ para $`x>0`$: $`\dfrac13x(v'x^3+3vx^2)=x^3\sqrt{1-v^2}+vx^3`$, es decir, $`xv'=3\sqrt{1-v^2}`$.
3. **Soluciones constantes:** $`v=\pm1`$; para $`x>0`$ sirve $`v=1`$, es decir, $`y^2=x^3`$.
4. **Separamos:** $`\dfrac{dv}{\sqrt{1-v^2}}=\dfrac{3\,dx}{x}`$, $`\arcsin v=3\ln x+C`$, $`y^2=x^3\sin(3\ln x+C)`$.
5. **Para $`x<0`$:** $`\sqrt{x^6}=-x^3`$, $`xv'=-3\sqrt{1-v^2}`$, $`\arcsin v=C-3\ln|x|`$, y la solución constante es $`v=-1`$, es decir, $`y^2=-x^3`$.

**Respuesta:** para $`x>0`$: $`y^2=x^3\sin(3\ln x+C)`$ e $`y^2=x^3`$; para $`x<0`$: $`y^2=x^3\sin\left(C-3\ln|x|\right)`$ e $`y^2=-x^3`$.

**Comprobación.** $`y^2=x^3`$ ($`x>0`$): $`2yy'=3x^2`$, $`\dfrac23xyy'=x^3`$, y $`\sqrt{x^6-x^6}+x^3=x^3`$. ✓ La solución general para $`x>0`$ está comprobada con sympy. ✓

## Problema 129

**Enunciado.** $`2y+(x^2y+1)\,xy'=0`$.

**Solución.**
1. **Dimensiones:** $`y`$ tiene $`m`$, $`x^3yy'`$ tiene $`2m+2`$, $`xy'`$ tiene $`m`$; la igualdad $`m=2m+2`$ da $`m=-2`$.
2. **Cambio** $`y=\dfrac{u}{x^2}`$, $`y'=\dfrac{u'}{x^2}-\dfrac{2u}{x^3}`$: $`2u+(u+1)(xu'-2u)=0`$, es decir, $`(u+1)\,xu'=2u^2`$.
3. **Solución constante** $`u=0`$: $`y=0`$; la recta $`x=0`$ también es una curva integral.
4. **Separamos:** $`\dfrac{(u+1)\,du}{u^2}=\dfrac{2\,dx}{x}`$, $`\ln|u|-\dfrac1u=2\ln|x|+c`$, es decir, $`\ln|y|-\dfrac{1}{x^2y}=C`$.

**Respuesta:** $`\ln|y|-\dfrac{1}{x^2y}=C`$; $`y=0`$; $`x=0`$.

**Comprobación.** Para $`U=\ln|y|-\dfrac{1}{x^2y}`$: $`U'_x=\dfrac{2}{x^3y}`$, $`U'_y=\dfrac1y+\dfrac{1}{x^2y^2}`$; $`2y\,U'_y-(x^2y+1)\,x\,U'_x=2+\dfrac{2}{x^2y}-\dfrac{2(x^2y+1)}{x^2y}=0`$. ✓

## Problema 130

**Enunciado.** Hallar las trayectorias que cortan las curvas de la familia dada con un ángulo de $`45°`$, midiéndose el ángulo desde la tangente a la curva hasta la tangente a la trayectoria en sentido negativo: a) $`y=x\ln Cx`$; b) $`(x-3y)^4=Cxy^6`$.

**Solución** ([trayectorias isogonales](<Filippov — teoría.md#trayectorias-ortogonales-e-isogonales>)). Si una curva de la familia tiene pendiente $`f`$ y el ángulo de $`45°`$ se mide en sentido horario, la pendiente de la trayectoria es $`\dfrac{f-1}{1+f}`$.

**a)**
1. **Ecuación de la familia:** $`y'=\ln Cx+1=\dfrac yx+1`$, es decir, $`f=\dfrac yx+1`$.
2. **Trayectorias:** $`y'=\dfrac{f-1}{1+f}=\dfrac{y}{2x+y}`$: homogénea.
3. **Cambio** $`y=ux`$: $`xu'=\dfrac{u}{2+u}-u=-\dfrac{u(1+u)}{2+u}`$; $`u=0`$ y $`u=-1`$ dan las soluciones $`y=0`$, $`y=-x`$.
4. **Separamos:** $`\dfrac{(2+u)\,du}{u(1+u)}=-\dfrac{dx}{x}`$; $`\dfrac{2+u}{u(1+u)}=\dfrac2u-\dfrac{1}{1+u}`$, luego $`\dfrac{u^2}{1+u}=\dfrac Cx`$, es decir, $`y^2=C(x+y)`$; $`y=0`$ está incluida para $`C=0`$.

**b)**
1. **Ecuación de la familia.** Tomamos logaritmos: $`4\ln|x-3y|=\ln|C|+\ln|x|+6\ln|y|`$; derivamos: $`\dfrac{4(1-3y')}{x-3y}=\dfrac1x+\dfrac{6y'}{y}`$, de donde $`f=y'=\dfrac{y(x+y)}{2x(x-y)}`$.
2. **Trayectorias:** $`y'=\dfrac{f-1}{1+f}=\dfrac{y^2+3xy-2x^2}{2x^2-xy+y^2}=\dfrac{u^2+3u-2}{u^2-u+2}`$.
3. **Cambio** $`y=ux`$: $`xu'=-\dfrac{u^3-2u^2-u+2}{u^2-u+2}=-\dfrac{(u-2)(u-1)(u+1)}{u^2-u+2}`$; $`u=2`$, $`u=1`$, $`u=-1`$ son soluciones.
4. **Separamos:** $`\dfrac{u^2-u+2}{(u-2)(u-1)(u+1)}=\dfrac{4/3}{u-2}-\dfrac{1}{u-1}+\dfrac{2/3}{u+1}`$, luego $`\dfrac43\ln|u-2|-\ln|u-1|+\dfrac23\ln|u+1|=-\ln|x|+c`$, es decir, $`\dfrac{(u-2)^4(u+1)^2}{(u-1)^3}=\dfrac{C}{x^3}`$.
5. **Volvemos:** $`(y-2x)^4(x+y)^2=C(y-x)^3`$; $`u=2`$ y $`u=-1`$ están incluidas para $`C=0`$, $`u=1`$ ($`y=x`$) aparte.

**Respuesta:** a) $`y^2=C(x+y)`$ e $`y=-x`$; b) $`(y-2x)^4(x+y)^2=C(y-x)^3`$ e $`y=x`$.

**Comprobación.** En ambos apartados sympy comprueba la ecuación de la familia, la fórmula $`\dfrac{f-1}{1+f}`$ y la integral general de las trayectorias. Por ejemplo, a) $`y=-x`$: $`y'=-1=\dfrac{-x}{2x-x}`$. ✓

## Problema 131

**Enunciado.** Hallar la curva tal que el punto donde cualquier tangente corta al eje de abscisas equidista del punto de tangencia y del origen de coordenadas.

**Solución.**
1. **La tangente** ([fórmulas](<Filippov — teoría.md#la-recta-tangente-en-problemas-geométricos>)) en $`(x,y)`$ corta al eje $`Ox`$ en $`T=\left(x-\dfrac{y}{y'},0\right)`$.
2. **Condición:** $`|OT|^2=|TP|^2`$ con $`P=(x,y)`$: $`\left(x-\dfrac{y}{y'}\right)^2=\dfrac{y^2}{y'^2}+y^2`$, es decir, $`x^2-\dfrac{2xy}{y'}=y^2`$, $`y'=\dfrac{2xy}{x^2-y^2}`$.
3. **Homogénea:** $`y=ux`$, $`xu'=\dfrac{2u}{1-u^2}-u=\dfrac{u(1+u^2)}{1-u^2}`$.
4. **Separamos:** $`\dfrac{(1-u^2)\,du}{u(1+u^2)}=\dfrac{dx}{x}`$; $`\dfrac{1-u^2}{u(1+u^2)}=\dfrac1u-\dfrac{2u}{1+u^2}`$, luego $`\dfrac{u}{1+u^2}=Cx`$, es decir, $`y=C(x^2+y^2)`$.

**Respuesta:** las circunferencias $`x^2+y^2=Cy`$, con centro en el eje $`Oy`$ y tangentes al eje $`Ox`$ en el origen.

**Comprobación.** Con $`y'=\dfrac{2xy}{x^2-y^2}`$ la igualdad del paso 2 se cumple idénticamente; la integral general $`\dfrac{x^2+y^2}{y}=C`$ está comprobada con sympy. ✓

## Problema 132

**Enunciado.** Hallar la curva tal que la distancia de cualquier tangente al origen de coordenadas es igual a la abscisa del punto de tangencia.

**Solución.**
1. **La distancia** de $`O`$ a la tangente ([fórmulas](<Filippov — teoría.md#la-recta-tangente-en-problemas-geométricos>)) es $`\dfrac{|y-xy'|}{\sqrt{1+y'^2}}`$. Condición: $`(y-xy')^2=x^2(1+y'^2)`$.
2. **Simplificamos:** $`y^2-2xyy'=x^2`$, $`y'=\dfrac{y^2-x^2}{2xy}`$: homogénea.
3. **Cambio** $`y=ux`$: $`xu'=\dfrac{u^2-1}{2u}-u=-\dfrac{1+u^2}{2u}`$.
4. **Separamos:** $`\dfrac{2u\,du}{1+u^2}=-\dfrac{dx}{x}`$, $`\ln(1+u^2)=-\ln|x|+c`$, $`1+u^2=\dfrac Cx`$, es decir, $`x^2+y^2=Cx`$.

**Respuesta:** las circunferencias $`x^2+y^2=Cx`$, con centro en el eje $`Ox`$ y que pasan por el origen.

**Comprobación.** Con $`y'=\dfrac{y^2-x^2}{2xy}`$ la igualdad del paso 1 se cumple idénticamente; la integral general $`\dfrac{x^2+y^2}{x}=C`$ está comprobada con sympy. ✓ Geométricamente: para una circunferencia de centro $`(R,0)`$ la tangente es perpendicular al radio, y la distancia de $`O`$ a ella es $`|x|`$.

## Problema 133

**Enunciado.** ¿Para qué $`\alpha`$ y $`\beta`$ la ecuación $`y'=ax^{\alpha}+by^{\beta}`$ se reduce a una homogénea mediante el cambio $`y=z^m`$?

**Solución.**
1. **Cambio** $`y=z^m`$: $`mz^{m-1}z'=ax^{\alpha}+bz^{m\beta}`$, es decir, $`z'=\dfrac amx^{\alpha}z^{1-m}+\dfrac bmz^{m\beta-m+1}`$.
2. **Homogeneidad** ([homogéneas generalizadas](<Filippov — teoría.md#ecuaciones-homogéneas-generalizadas>)): el segundo miembro debe tener dimensión cero, es decir, $`\alpha+1-m=0`$ y $`m\beta-m+1=0`$.
3. **Resolvemos:** $`m=\alpha+1`$ y $`\beta=\dfrac{m-1}{m}=\dfrac{\alpha}{\alpha+1}`$, lo que para $`\alpha\beta\neq0`$ equivale a $`\dfrac1\beta-\dfrac1\alpha=1`$.
4. **Ejemplos:** el problema 125 ($`\alpha=1`$, $`\beta=\dfrac12`$, $`m=2`$) y el problema 126 ($`\alpha=-2`$, $`\beta=2`$, $`m=-1`$).

**Respuesta:** cuando $`\dfrac1\beta-\dfrac1\alpha=1`$; entonces $`m=\alpha+1`$. (Si $`a=0`$ o $`b=0`$, las variables se separan de todos modos.)

**Comprobación.** Con $`m=\alpha+1`$, $`\beta=\dfrac{\alpha}{\alpha+1}`$: $`m\beta-m+1=\alpha-\alpha-1+1=0`$ y $`\dfrac1\beta-\dfrac1\alpha=\dfrac{\alpha+1}{\alpha}-\dfrac1\alpha=1`$. ✓

## Problema 134

**Enunciado.** Sea $`k_0`$ una raíz de la ecuación $`f(k)=k`$. Demostrar que: 1) si $`f'(k_0)<1`$, ninguna solución de la ecuación $`y'=f\!\left(\dfrac yx\right)`$ es tangente a la recta $`y=k_0x`$ en el origen; 2) si $`f'(k_0)>1`$, infinitas soluciones son tangentes a esa recta.

**Solución.**
1. **Reducción a $`u`$.** Con $`y=ux`$ la ecuación queda $`xu'=g(u)`$, donde $`g(u)=f(u)-u`$, $`g(k_0)=0`$, $`g'(k_0)=f'(k_0)-1=\lambda`$ ([rayos y curvas](<Filippov — teoría.md#rayos-y-curvas-integrales-de-una-ecuación-homogénea>)).
2. **Tangencia.** La curva $`y=xu(x)`$ es tangente a la recta $`y=k_0x`$ en el origen si y solo si $`u(x)\to k_0`$ cuando $`x\to0`$: entonces $`\dfrac yx\to k_0`$ e $`y'=f(u)\to f(k_0)=k_0`$.
3. **Comportamiento cerca de $`k_0`$.** Sea $`f`$ suave y $`\lambda\neq0`$. Entonces $`\dfrac{1}{g(u)}=\dfrac{1}{\lambda(u-k_0)}+O(1)`$ y, separando variables, para una solución con $`u\neq k_0`$
```math
\ln|x|=\int\frac{du}{g(u)}=\frac1\lambda\ln|u-k_0|+O(1).
```
4. **Caso $`\lambda<0`$** ($`f'(k_0)<1`$): cuando $`u\to k_0`$ el segundo miembro tiende a $`+\infty`$, así que $`|x|\to\infty`$. Por tanto $`u(x)\to k_0`$ solo es posible cuando $`x\to\infty`$, no cuando $`x\to0`$: ninguna solución (salvo el propio rayo) es tangente a la recta en el origen.
5. **Caso $`\lambda>0`$** ($`f'(k_0)>1`$): cuando $`u\to k_0`$ el segundo miembro tiende a $`-\infty`$, es decir, $`x\to0`$. Toda solución con un valor inicial de $`u`$ suficientemente próximo a $`k_0`$ tiende a $`k_0`$ cuando $`x\to0`$: hay infinitas; aproximadamente $`u-k_0\approx C|x|^{\lambda}`$.

**Respuesta:** demostrado: si $`f'(k_0)<1`$ no hay soluciones tangentes; si $`f'(k_0)>1`$ hay infinitas ($`u-k_0\approx C|x|^{f'(k_0)-1}`$).

**Comprobación.** El caso modelo $`f(u)=k_0+(1+\lambda)(u-k_0)`$: las soluciones son $`y=x\left(k_0+C|x|^{\lambda}\right)`$ (comprobado con sympy). Ejemplos: $`xy'=2y`$ ($`k_0=0`$, $`f'=2>1`$): todas las parábolas $`y=Cx^2`$ son tangentes al eje $`Ox`$ en el origen; $`xy'=-y`$ ($`f'=-1<1`$): las hipérbolas $`y=\dfrac Cx`$ no lo son. ✓

## Problema 135

**Enunciado.** Esbozar aproximadamente las curvas integrales de las ecuaciones siguientes (sin resolverlas): a) $`y'=\dfrac{y(2y-x)}{x^2}`$; b) $`y'=\dfrac{2y^2-x^2}{xy}`$; c) $`y'=\dfrac{2y^3-x^2y}{2x^2y-x^3}`$; d\*) $`xy'=y+\sqrt{y^2+\dfrac{y^3}{x}}`$.

*Indicación.* La tangente del ángulo entre el rayo $`y=kx`$ y la curva integral de la ecuación $`y'=f(y/x)`$ que lo corta es $`\dfrac{f(k)-k}{1+kf(k)}`$.

**Solución** ([rayos y curvas](<Filippov — teoría.md#rayos-y-curvas-integrales-de-una-ecuación-homogénea>)). Por qué vale la fórmula: el rayo tiene pendiente $`k=\operatorname{tg}\alpha`$, la curva sobre él tiene pendiente $`f(k)=\operatorname{tg}\beta`$, y $`\operatorname{tg}(\beta-\alpha)=\dfrac{\operatorname{tg}\beta-\operatorname{tg}\alpha}{1+\operatorname{tg}\alpha\operatorname{tg}\beta}`$. El plan para cada ecuación: hallar los rayos integrales ($`f(k)=k`$), ver por el signo de $`f(k)-k`$ hacia dónde giran las curvas y, con $`f'(k_0)`$ (problema 134), si son tangentes a los rayos en el origen. Las soluciones exactas se dan solo para comprobar los dibujos.

**a)** $`f(k)=2k^2-k`$.
1. $`f(k)-k=2k(k-1)`$: los rayos integrales son $`y=0`$ e $`y=x`$; respecto de los rayos, las curvas giran en sentido antihorario si $`k<0`$ y $`k>1`$, en sentido horario si $`0<k<1`$.
2. $`f'(k)=4k-1`$: $`f'(0)=-1<1`$, ninguna curva es tangente a $`y=0`$ en el origen; $`f'(1)=3>1`$, infinitas curvas son tangentes a la recta $`y=x`$.
3. La recta $`x=0`$ también es una curva integral. Control: $`y=\dfrac{x}{1-Cx^2}`$.

**b)** $`f(k)=\dfrac{2k^2-1}{k}`$.
1. $`f(k)-k=\dfrac{k^2-1}{k}`$: los rayos integrales son $`y=\pm x`$, y además el eje $`x=0`$.
2. $`f'(k)=2+\dfrac{1}{k^2}`$, $`f'(\pm1)=3>1`$: todas las curvas son tangentes a las rectas $`y=\pm x`$ en el origen.
3. La isoclina $`k=0`$: $`y=\pm\dfrac{x}{\sqrt2}`$. Control: $`y^2=x^2+Cx^4`$ (curvas en forma de ocho para $`C<0`$).

**c)** $`f(k)=\dfrac{k(2k^2-1)}{2k-1}`$.
1. $`f(k)-k=\dfrac{2k^2(k-1)}{2k-1}`$: los rayos integrales son $`y=0`$ e $`y=x`$; sobre la recta $`y=\dfrac x2`$ las tangentes son verticales; el eje $`x=0`$ es una curva integral.
2. $`f'(1)=3>1`$: infinitas curvas son tangentes a $`y=x`$ en el origen. Para $`k_0=0`$ se tiene $`f'(0)=1`$: el problema 134 no se aplica; como $`xu'\approx2u^2`$, $`u\approx-\dfrac{1}{2\ln|x|}\to0`$: también infinitas curvas se acercan al eje $`Ox`$ en el origen (por un lado). Control: $`y-x=Cx^2y\,e^{x/y}`$.

**d\*)** Dominio: $`y^2+\dfrac{y^3}{x}\ge0`$, es decir, $`u\ge-1`$, $`u=\dfrac yx`$.
1. Para $`x>0`$: $`f(u)=u+|u|\sqrt{1+u}`$; $`f(u)-u=|u|\sqrt{1+u}\ge0`$: respecto de los rayos, las curvas giran siempre en sentido antihorario; los rayos integrales son $`y=0`$ e $`y=-x`$.
2. Cuando $`u\to0^+`$, $`f'=2>1`$: las curvas de la región $`u>0`$ son tangentes a $`y=0`$ en el origen; las de la región $`u<0`$ ($`f'=0<1`$) no. Cuando $`u\to-1`$ la derivada de $`\sqrt{1+u}`$ no está acotada: las curvas llegan tangentes al rayo $`y=-x`$ en puntos distintos de $`O`$ (allí falla la unicidad).
3. Para $`x<0`$, $`f(u)=u-|u|\sqrt{1+u}`$, y el dibujo es análogo, con giro en sentido horario.
4. Control: $`y=\dfrac{4Cx^2}{(1-Cx)^2}`$ (en intervalos adecuados), $`y=0`$, $`y=-x`$.

**Respuesta:** véanse las figuras.

**Comprobación.** Las soluciones de control de los cuatro apartados están comprobadas con sympy por sustitución. ✓

![isoclines-filippov-135a.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-135a.png)

![isoclines-filippov-135b.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-135b.png)

![isoclines-filippov-135c.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-135c.png)

![isoclines-filippov-135d.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-135d.png)
