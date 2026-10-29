---
id: idz-08
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/higher-order
added_by: claude
---
# Tarea 08 — Reducción del orden

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 08 — Reducción del orden.md`](<../../../diffeq/es/Tareas/Tarea 08 — Reducción del orden.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 08 — Понижение порядка.md>) · [EN](<../../en/Assignments/Assignment 08 — Reduction of order.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 8 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy (`python3 scripts/check_solutions.py`). La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva las ecuaciones.

Este tema no está en las clases. Esquema:
- no aparece $`y`$ (solo $`x`$, $`y'`$, $`y''`$, …): $`y'=p(x)`$, $`y''=p'`$; si tampoco aparece $`y'`$, entonces $`y''=z(x)`$, etc.;
- no aparece $`x`$: $`y'=p(y)`$, $`y''=p\,\dfrac{dp}{dy}`$;
- la ecuación es una derivada total: $`\bigl(\Phi(x,y,y')\bigr)'=0\Rightarrow\Phi=C_1`$.
Al reducir el orden se pierden las soluciones por las que se dividió ($`p=0`$, es decir, $`y=C`$, etc.).

## Variante 1

**Enunciado.** $`x^2y''=y'^2`$.

**Solución.** $`y'=p(x)`$: $`x^2p'=p^2`$. $`p=0`$ da $`y=C`$. Si no, $`\dfrac{dp}{p^2}=\dfrac{dx}{x^2}`$, $`-\dfrac1p=-\dfrac1x-C_1`$, $`p=\dfrac{x}{1+C_1x}`$. Con $`C_1=0`$: $`y=\dfrac{x^2}2+C_2`$. Con $`C_1\neq0`$: $`\dfrac{x}{1+C_1x}=\dfrac1{C_1}-\dfrac{1}{C_1(1+C_1x)}`$, $`y=\dfrac{x}{C_1}-\dfrac{\ln|1+C_1x|}{C_1^2}+C_2`$.

**Respuesta:** $`y=\dfrac{x}{C_1}-\dfrac{\ln|1+C_1x|}{C_1^2}+C_2`$; $`y=\dfrac{x^2}{2}+C`$; $`y=C`$.

**Comprobación.** $`y'=\dfrac1{C_1}-\dfrac{1}{C_1(1+C_1x)}=\dfrac{x}{1+C_1x}`$, $`y''=\dfrac{1}{(1+C_1x)^2}`$, $`x^2y''=\dfrac{x^2}{(1+C_1x)^2}=y'^2`$. ✓ $`y=\dfrac{x^2}2+C`$: $`x^2\cdot1=x^2`$. ✓

## Variante 2

**Enunciado.** $`y^3y''=1`$.

**Solución.** No aparece $`x`$: $`y'=p(y)`$, $`y''=pp'`$. $`y^3pp'=1`$, $`p\,dp=\dfrac{dy}{y^3}`$, $`p^2=C_1-\dfrac1{y^2}`$. Entonces $`\dfrac{y\,dy}{\sqrt{C_1y^2-1}}=\pm dx`$, $`\dfrac{\sqrt{C_1y^2-1}}{C_1}=\pm(x+C_2)`$, $`C_1y^2-1=C_1^2(x+C_2)^2`$.

**Respuesta:** $`C_1y^2-1=(C_1x+C_2)^2`$.

**Comprobación.** Sea $`w=C_1x+C_2`$, $`y^2=\dfrac{1+w^2}{C_1}`$. Entonces $`yy'=w`$; derivando otra vez: $`y'^2+yy''=C_1`$, $`yy''=C_1-\dfrac{w^2}{y^2}=\dfrac{C_1y^2-w^2}{y^2}=\dfrac1{y^2}`$, es decir, $`y^3y''=1`$. ✓

## Variante 3

**Enunciado.** $`y''=2yy'`$.

**Solución.** Ambos miembros son derivadas: $`(y')'=(y^2)'`$, por tanto $`y'=y^2+C_1`$.
- $`C_1=a^2>0`$: $`\dfrac{dy}{y^2+a^2}=dx`$, $`\dfrac1a\operatorname{arctg}\dfrac ya=x+c`$, $`y=a\operatorname{tg}(ax+b)`$.
- $`C_1=-a^2<0`$: $`\dfrac{dy}{y^2-a^2}=dx`$, $`\dfrac1{2a}\ln\Bigl|\dfrac{y-a}{y+a}\Bigr|=x+c`$, $`y=a\,\dfrac{1+Ke^{2ax}}{1-Ke^{2ax}}`$.
- $`C_1=0`$: $`-\dfrac1y=x+C`$.
- Al dividir entre $`y^2+C_1`$ se pierden las constantes $`y=C`$; también son soluciones.

**Respuesta:** $`y=C_1\operatorname{tg}(C_1x+C_2)`$; $`y=C_1\,\dfrac{1+C_2e^{2C_1x}}{1-C_2e^{2C_1x}}`$; $`y=-\dfrac{1}{x+C}`$; $`y=C`$.

**Comprobación.** Basta comprobar $`y'=y^2+K`$: entonces $`y''=2yy'`$. Para $`y=C_1\operatorname{tg}(C_1x+C_2)`$: $`y'=C_1^2(1+\operatorname{tg}^2)=C_1^2+y^2`$. ✓ Para la segunda familia con $`E=C_2e^{2C_1x}`$: $`y'=\dfrac{4C_1^2E}{(1-E)^2}`$ y $`y^2-C_1^2=\dfrac{C_1^2\bigl[(1+E)^2-(1-E)^2\bigr]}{(1-E)^2}=\dfrac{4C_1^2E}{(1-E)^2}`$. ✓ Para $`y=-\dfrac1{x+C}`$: $`y'=\dfrac1{(x+C)^2}=y^2`$. ✓

## Variante 4

**Enunciado.** $`y''(e^x+1)+y'=0`$.

**Solución.** No aparece $`y`$: $`y'=p`$, $`\dfrac{dp}{p}=-\dfrac{dx}{e^x+1}`$. $`\displaystyle\int\frac{dx}{1+e^x}=\int\frac{e^{-x}\,dx}{e^{-x}+1}=-\ln(1+e^{-x})`$, por tanto $`\ln|p|=\ln(1+e^{-x})+c`$, $`p=C_1(1+e^{-x})`$ ($`p=0`$ queda incluida con $`C_1=0`$). $`y=C_1(x-e^{-x})+C_2`$.

**Respuesta:** $`y=C_1(x-e^{-x})+C_2`$.

**Comprobación.** $`y'=C_1(1+e^{-x})`$, $`y''=-C_1e^{-x}`$; $`-C_1e^{-x}(e^x+1)+C_1(1+e^{-x})=0`$. ✓

## Variante 5

**Enunciado.** $`yy''=y'^2-y'^3`$.

**Solución.** No aparece $`x`$: $`y'=p(y)`$, $`ypp'=p^2-p^3`$. $`p=0`$: $`y=C`$. Si no, $`yp'=p(1-p)`$; $`p=1`$ da $`y=x+C`$; para $`p\neq0,1`$: $`\dfrac{dp}{p(1-p)}=\dfrac{dy}{y}`$, $`\dfrac{p}{1-p}=Ky`$, $`p=\dfrac{Ky}{1+Ky}`$. Entonces $`\dfrac{(1+Ky)\,dy}{Ky}=dx`$, $`\dfrac1K\ln|y|+y=x+C_2`$. Con $`C_1=\dfrac1K`$: $`y+C_1\ln|y|=x+C_2`$; la solución $`y=x+C`$ queda incluida con $`C_1=0`$.

**Respuesta:** $`y+C_1\ln|y|=x+C_2`$; $`y=C`$.

**Comprobación.** Derivamos: $`y'\Bigl(1+\dfrac{C_1}{y}\Bigr)=1`$, $`y'=\dfrac{y}{y+C_1}`$, $`y''=\dfrac{C_1y'}{(y+C_1)^2}=\dfrac{C_1y}{(y+C_1)^3}`$. Entonces $`yy''=\dfrac{C_1y^2}{(y+C_1)^3}`$ y $`y'^2-y'^3=\dfrac{y^2(y+C_1)-y^3}{(y+C_1)^3}=\dfrac{C_1y^2}{(y+C_1)^3}`$. ✓

## Variante 6

**Enunciado.** $`2yy''=y^2+y'^2`$.

**Solución.**
1. No aparece $`x`$: $`y'=p(y)`$, $`z=p^2`$, $`z'=2pp'`$. La ecuación: $`yz'=y^2+z`$, es decir, $`\Bigl(\dfrac zy\Bigr)'=1`$, $`z=y^2+C_1y`$: $`y'^2=y^2+C_1y`$.
2. Conviene integrar con el cambio $`y=\pm u^2`$: entonces $`4u'^2=u^2\pm C_1`$, y tras derivar $`u''=\dfrac u4`$, $`u=C_1e^{x/2}+C_2e^{-x/2}`$ (lo mismo se obtiene sustituyendo $`y=\pm u^2`$ directamente en la ecuación original: $`4u^3u''=u^4`$).

**Respuesta:** $`y=\pm\bigl(C_1e^{x/2}+C_2e^{-x/2}\bigr)^2`$.

**Comprobación.** $`y=u^2`$, $`u''=\dfrac u4`$: $`y'=2uu'`$, $`y''=2u'^2+2uu''=2u'^2+\dfrac{u^2}2`$; $`2yy''=4u^2u'^2+u^4=y'^2+y^2`$. ✓ Para $`y=-u^2`$ todos los términos cambian de signo a la vez. ✓

## Variante 7

**Enunciado.** $`y''^2+y'=xy''`$.

**Solución.** No aparece $`y`$: $`y'=p(x)`$: $`p=xp'-p'^2`$, una ecuación de Clairaut para $`p(x)`$. La solución general es $`p=C_1x-C_1^2`$, $`y=\dfrac{C_1x^2}{2}-C_1^2x+C_2`$. Singular: $`x-2p'=0`$, $`p'=\dfrac x2`$, $`p=\dfrac{x^2}{2}-\dfrac{x^2}{4}=\dfrac{x^2}{4}`$, $`y=\dfrac{x^3}{12}+C`$.

**Respuesta:** $`y=\dfrac{C_1x^2}{2}-C_1^2x+C_2`$; $`y=\dfrac{x^3}{12}+C`$.

**Comprobación.** $`y'=C_1x-C_1^2`$, $`y''=C_1`$: $`C_1^2+C_1x-C_1^2=C_1x=xy''`$. ✓ $`y'=\dfrac{x^2}4`$, $`y''=\dfrac x2`$: $`\dfrac{x^2}4+\dfrac{x^2}4=x\cdot\dfrac x2`$. ✓

## Variante 8

**Enunciado.** $`xy'''=y''-xy''`$.

**Solución.** $`z=y''`$: $`xz'=z(1-x)`$, $`\dfrac{dz}{z}=\Bigl(\dfrac1x-1\Bigr)dx`$, $`z=C_1xe^{-x}`$. Integramos: $`y'=-C_1(x+1)e^{-x}+C_2`$, $`y=C_1(x+2)e^{-x}+C_2x+C_3`$.

**Respuesta:** $`y=C_1(x+2)e^{-x}+C_2x+C_3`$.

**Comprobación.** $`y'=-C_1(x+1)e^{-x}+C_2`$, $`y''=C_1xe^{-x}`$, $`y'''=C_1(1-x)e^{-x}`$; $`xy'''=C_1x(1-x)e^{-x}=y''(1-x)`$. ✓

## Variante 9

**Enunciado.** $`y''=e^{y}`$.

**Solución.** Multiplicamos por $`2y'`$: $`(y'^2)'=(2e^{y})'`$, $`y'^2=2e^{y}+C`$. Separamos las variables: $`\dfrac{dy}{\sqrt{2e^y+C}}=\pm dx`$ (para $`C\neq0`$, el cambio $`t=\sqrt{2e^y+C}`$). Tres casos:
- $`C=0`$: $`e^{-y/2}\,dy=\pm\sqrt2\,dx`$, $`e^{-y/2}=\dfrac{x+C_2}{\sqrt2}`$, $`e^{y}=\dfrac{2}{(x+C_2)^2}`$;
- $`C=C_1^2>0`$: $`e^{y}=\dfrac{C_1^2}{2\operatorname{sh}^2\bigl(\frac{C_1x}{2}+C_2\bigr)}`$;
- $`C=-C_1^2<0`$: $`e^{y}=\dfrac{C_1^2}{2\cos^2\bigl(\frac{C_1x}{2}+C_2\bigr)}`$.

**Respuesta:** $`y=\ln\dfrac{C_1^2}{2\operatorname{sh}^2\bigl(\frac{C_1x}{2}+C_2\bigr)}`$; $`y=\ln\dfrac{C_1^2}{2\cos^2\bigl(\frac{C_1x}{2}+C_2\bigr)}`$; $`y=\ln\dfrac{2}{(x+C)^2}`$.

**Comprobación.** Sea $`s=\frac{C_1x}2+C_2`$. Primera: $`y'=-C_1\operatorname{cth}s`$, $`y''=\dfrac{C_1^2}{2\operatorname{sh}^2s}=e^{y}`$. ✓ Segunda: $`y'=C_1\operatorname{tg}s`$, $`y''=\dfrac{C_1^2}{2\cos^2s}=e^y`$. ✓ Tercera: $`y'=-\dfrac{2}{x+C}`$, $`y''=\dfrac{2}{(x+C)^2}=e^y`$. ✓

## Variante 10

**Enunciado.** $`2y'(y''+2)=xy''^2`$.

**Solución.** No aparece $`y`$: $`y'=p`$, $`p'=q`$: $`p=\dfrac{xq^2}{2(q+2)}`$, una ecuación de Lagrange para $`p(x)`$ con $`\varphi(q)=\dfrac{q^2}{2(q+2)}`$. Derivamos respecto de $`x`$: $`q=\varphi(q)+x\varphi'(q)\,q'`$, donde $`q-\varphi(q)=\dfrac{q(q+4)}{2(q+2)}`$, $`\varphi'(q)=\dfrac{q(q+4)}{2(q+2)^2}`$.
- $`q=0`$: $`p=0`$, $`y=C`$.
- $`q=-4`$: $`p=\dfrac{16x}{-4}=-4x`$, $`y=-2x^2+C`$.
- Si no, $`1=\dfrac{x}{q+2}\,\dfrac{dq}{dx}`$, $`q+2=C_1x`$, $`p=\dfrac{x(C_1x-2)^2}{2C_1x}=\dfrac{(C_1x-2)^2}{2C_1}`$, $`y=\dfrac{(C_1x-2)^3}{6C_1^2}+C_2`$.

**Respuesta:** $`y=\dfrac{(C_1x-2)^3}{6C_1^2}+C_2`$; $`y=-2x^2+C`$; $`y=C`$.

**Comprobación.** $`y'=\dfrac{(C_1x-2)^2}{2C_1}`$, $`y''=C_1x-2`$: $`2y'(y''+2)=\dfrac{(C_1x-2)^2}{C_1}\cdot C_1x=x(C_1x-2)^2=xy''^2`$. ✓ $`y=-2x^2+C`$: $`2(-4x)(-4+2)=16x=x\cdot16`$. ✓ $`y=C`$: $`0=0`$. ✓
