---
id: filippov-01
type: filippov
status: checked-with-sympy
tags:
- filippov
- added-by-claude
- ode/first-order
added_by: claude
---
# Filippov §1 — Isoclinas

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Filippov/Filippov §1 — Isoclinas.md`](<../../../diffeq/es/Filippov/Filippov §1 — Isoclinas.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/Филиппов/Филиппов §1 — Изоклины.md>) · [EN](<../../en/Filippov/Filippov §1 — Isoclines.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — libro de problemas de A. F. Filippov**
>
> Problemas 1–16 del § 1 de «Problemas de ecuaciones diferenciales» de A. F. Filippov. Los pasos de las soluciones enlazan con la [teoría breve](<Filippov — teoría.md>). Las fórmulas de las isoclinas, de la segunda derivada y las soluciones exactas (cuando la ecuación se puede resolver) están comprobadas con sympy (`python3 scripts/check_solutions.py`); las figuras las dibuja `scripts/build_figures.py`.

Navegación: [índice](<Filippov — índice.md>) · [teoría](<Filippov — teoría.md>) · siguiente: [§2](<Filippov §2 — Ecuaciones de variables separables.md>)

**En los problemas 1–14, esbozar (aproximadamente) con ayuda de las isoclinas las soluciones de las ecuaciones dadas.**

El plan es siempre el mismo ([método de las isoclinas](<Filippov — teoría.md#campo-de-direcciones-e-isoclinas>)): las isoclinas $`f(x,y)=k`$; la isoclina $`k=0`$ y el signo de $`y'`$; [extremos y puntos de inflexión](<Filippov — teoría.md#extremos-y-puntos-de-inflexión-de-las-soluciones>) con la fórmula $`y''=f'_x+f\,f'_y`$; curvas especiales, simetrías, comportamiento en el infinito; el esbozo. Cuando la ecuación se puede resolver, se da la solución exacta para comprobar el dibujo.

En las figuras: los trazos grises son el campo de direcciones; las líneas de color son isoclinas (azules si $`k<0`$, gris si $`k=0`$, rojas si $`k>0`$); las negras son curvas integrales; una línea negra discontinua es una isoclina o una recta que es a la vez solución; los puntos verdes forman la curva de inflexión $`y''=0`$.

## Problema 1

**Enunciado.** $`y'=y-x^2`$.

**Solución.**
1. **Isoclinas** ([isoclinas](<Filippov — teoría.md#campo-de-direcciones-e-isoclinas>)): $`y-x^2=k`$, es decir, las parábolas $`y=x^2+k`$: la parábola $`y=x^2`$ desplazada verticalmente.
2. **Signo de $`y'`$.** Por encima de la parábola $`y=x^2`$ las soluciones crecen, por debajo decrecen; la propia $`y=x^2`$ es la isoclina $`k=0`$, donde están los extremos.
3. **Segunda derivada** ([extremos e inflexiones](<Filippov — teoría.md#extremos-y-puntos-de-inflexión-de-las-soluciones>)): $`y''=y'-2x=y-x^2-2x`$. En la isoclina $`k=0`$ queda $`y''=-2x`$: mínimos si $`x<0`$, máximos si $`x>0`$. Los puntos de inflexión están en la parábola $`y=x^2+2x`$.
4. **La solución separatriz.** La ecuación es [lineal](<Filippov — teoría.md#ecuaciones-lineales-de-primer-orden>): $`y'-y=-x^2`$; buscando una solución particular polinómica se obtiene $`y=x^2+2x+2`$, y la solución general es $`y=x^2+2x+2+Ce^{x}`$. Si $`C>0`$ las soluciones van a $`+\infty`$, si $`C<0`$ a $`-\infty`$; cuando $`x\to-\infty`$ todas se acercan a la parábola $`y=x^2+2x+2`$.
5. **Esbozo**: véase la figura.

**Respuesta:** las isoclinas son las parábolas $`y=x^2+k`$; los mínimos de las soluciones están en la rama $`x<0`$ de la parábola $`y=x^2`$, los máximos en la rama $`x>0`$; los puntos de inflexión, en la parábola $`y=x^2+2x`$; las soluciones $`y=x^2+2x+2+Ce^{x}`$ están separadas por la parábola $`y=x^2+2x+2`$ (figura).

**Comprobación.** $`y=x^2+2x+2+Ce^{x}`$: $`y'=2x+2+Ce^{x}=y-x^2`$. ✓ En la parábola $`y=x^2+k`$: $`f=x^2+k-x^2=k`$. ✓

![isoclines-filippov-01.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-01.png)

## Problema 2

**Enunciado.** $`2(y+y')=x+3`$.

**Solución.**
1. **Isoclinas:** $`y'=\dfrac{x+3}{2}-y=k`$, es decir, las rectas paralelas $`y=\dfrac{x+3}{2}-k`$ de pendiente $`\dfrac12`$.
2. **Una isoclina que es solución.** Para $`k=\dfrac12`$ la isoclina $`y=\dfrac x2+1`$ tiene pendiente $`\dfrac12=k`$, así que es ella misma una curva integral ([paso 3 del método](<Filippov — teoría.md#campo-de-direcciones-e-isoclinas>)).
3. **Segunda derivada:** $`y''=\dfrac12-y'=y-\dfrac x2-1`$. Por encima de la recta $`y=\dfrac x2+1`$ las soluciones son convexas, por debajo cóncavas. En la isoclina $`k=0`$, es decir, $`y=\dfrac{x+3}{2}`$, $`y''=\dfrac12>0`$: solo mínimos. No hay puntos de inflexión: $`y''=0`$ solo en la propia solución $`y=\dfrac x2+1`$, y las demás soluciones no la cortan ([unicidad](<Filippov — teoría.md#existencia-y-unicidad>)).
4. **Solución exacta** (la ecuación es lineal): $`y=\dfrac x2+1+Ce^{-x}`$; cuando $`x\to+\infty`$ todas las soluciones se acercan a la recta $`y=\dfrac x2+1`$.

**Respuesta:** las isoclinas son las rectas $`y=\dfrac{x+3}{2}-k`$; la recta $`y=\dfrac x2+1`$ es una solución y la asíntota de todas las soluciones cuando $`x\to+\infty`$; las soluciones por encima de ella tienen un mínimo, las de debajo son crecientes (figura).

**Comprobación.** $`y=\dfrac x2+1+Ce^{-x}`$: $`2(y+y')=2\left(\dfrac x2+1+Ce^{-x}+\dfrac12-Ce^{-x}\right)=x+3`$. ✓

![isoclines-filippov-02.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-02.png)

## Problema 3

**Enunciado.** $`y'=\dfrac{x^2+y^2}{2}-1`$.

**Solución.**
1. **Isoclinas:** $`\dfrac{x^2+y^2}{2}-1=k`$, es decir, las circunferencias $`x^2+y^2=2(k+1)`$ centradas en el origen, $`k\ge-1`$; para $`k=-1`$ es el punto $`O`$.
2. **Signo de $`y'`$.** La isoclina $`k=0`$ es la circunferencia $`x^2+y^2=2`$: dentro de ella las soluciones decrecen, fuera crecen; la menor pendiente, $`-1`$, está en $`O`$.
3. **Segunda derivada:** $`y''=x+y\,y'=x+y\left(\dfrac{x^2+y^2}{2}-1\right)`$. En la circunferencia $`x^2+y^2=2`$ queda $`y''=x`$: mínimos si $`x>0`$, máximos si $`x<0`$. Los puntos de inflexión están en la curva $`x+\dfrac{y(x^2+y^2-2)}{2}=0`$, que pasa por $`O`$.
4. **Simetría:** $`f(-x,-y)=f(x,y)`$, así que junto con $`y=\varphi(x)`$ también $`y=-\varphi(-x)`$ es solución: el dibujo es simétrico respecto de $`O`$.
5. **En el infinito:** para $`|y|`$ grande se tiene $`y'\ge\dfrac{y^2}{2}-1`$, de modo que las soluciones se van al infinito para un $`x`$ finito: hacia la derecha a $`+\infty`$, hacia la izquierda a $`-\infty`$. (Es una ecuación de Riccati y no se resuelve por cuadraturas.)

**Respuesta:** las isoclinas son las circunferencias concéntricas $`x^2+y^2=2(k+1)`$; las soluciones decrecen dentro del disco $`x^2+y^2<2`$ y crecen fuera; los máximos de las soluciones están en la mitad izquierda y los mínimos en la mitad derecha de la circunferencia $`x^2+y^2=2`$; el dibujo es simétrico respecto de $`O`$ y las soluciones van a $`\pm\infty`$ para $`x`$ finitos (figura).

**Comprobación.** En la circunferencia $`x^2+y^2=2(k+1)`$: $`f=\dfrac{2(k+1)}{2}-1=k`$. ✓ Segunda derivada: $`f'_x+f\,f'_y=x+y\,f`$. ✓

![isoclines-filippov-03.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-03.png)

## Problema 4

**Enunciado.** $`(y^2+1)\,y'=y-x`$.

**Solución.**
1. **Isoclinas:** $`\dfrac{y-x}{y^2+1}=k`$, es decir, $`x=y-k(y^2+1)`$: parábolas de eje horizontal (abiertas hacia la izquierda si $`k>0`$, hacia la derecha si $`k<0`$); para $`k=0`$, la recta $`y=x`$.
2. **Signo de $`y'`$:** por encima de la recta $`y=x`$ las soluciones crecen, por debajo decrecen.
3. **Segunda derivada:** $`y''=f'_x+f\,f'_y=-\dfrac{1}{1+y^2}+\dfrac{(y-x)(1-y^2+2xy)}{(1+y^2)^3}`$. En la recta $`y=x`$ se tiene $`y''=-\dfrac1{1+x^2}<0`$: todos los extremos son máximos.
4. **Cada solución tiene un máximo.** En la recta $`y=x`$ una solución tiene pendiente $`0`$ y la recta pendiente $`1`$, así que las soluciones la cortan solo de arriba abajo (de izquierda a derecha), es decir, a lo sumo una vez. La cortan seguro: cuando $`x\to-\infty`$ la solución está por encima de la recta, cuando $`x\to+\infty`$ por debajo.
5. **En el infinito:** para $`|x|\to\infty`$ se tiene $`(y^2+1)\,y'\approx-x`$, luego $`\dfrac{y^3}{3}\approx-\dfrac{x^2}{2}`$ e $`y\approx-\sqrt[3]{\dfrac{3x^2}{2}}`$: ambos extremos van hacia abajo.

**Respuesta:** las isoclinas son las parábolas $`x=y-k(y^2+1)`$; cada solución está definida en toda la recta, tiene exactamente un máximo (en la recta $`y=x`$) y tiende a $`-\infty`$ cuando $`x\to\pm\infty`$, aproximadamente como $`-\sqrt[3]{\dfrac{3x^2}{2}}`$ (figura).

**Comprobación.** En la parábola $`x=y-k(y^2+1)`$: $`\dfrac{y-x}{y^2+1}=\dfrac{k(y^2+1)}{y^2+1}=k`$. ✓

![isoclines-filippov-04.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-04.png)

## Problema 5

**Enunciado.** $`yy'+x=0`$.

**Solución.**
1. **Isoclinas:** $`-\dfrac xy=k`$, es decir, las rectas $`y=-\dfrac xk`$ que pasan por el origen.
2. **Geometría del campo.** La isoclina tiene pendiente $`-\dfrac1k`$ y el campo sobre ella pendiente $`k`$: su producto es $`-1`$. El campo es perpendicular a los radios, así que las curvas integrales son circunferencias centradas en $`O`$.
3. **Extremos:** la isoclina $`k=0`$ es el eje $`x=0`$; $`y''=-\dfrac{x^2+y^2}{y^3}`$: máximos si $`y>0`$, mínimos si $`y<0`$. Sobre el eje $`Ox`$ el campo es vertical.
4. **Solución exacta** ([separación de variables](<Filippov — teoría.md#ecuaciones-de-variables-separables>)): $`y\,dy+x\,dx=0`$, $`x^2+y^2=C`$.

**Respuesta:** las circunferencias $`x^2+y^2=C`$ (como funciones, las semicircunferencias $`y=\pm\sqrt{C-x^2}`$) (figura).

**Comprobación.** $`y=\sqrt{C^2-x^2}`$: $`yy'=\sqrt{C^2-x^2}\cdot\dfrac{-x}{\sqrt{C^2-x^2}}=-x`$. ✓

![isoclines-filippov-05.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-05.png)

## Problema 6

**Enunciado.** $`xy'=2y`$.

**Solución.**
1. **Isoclinas:** $`\dfrac{2y}{x}=k`$, es decir, las rectas $`y=\dfrac{kx}{2}`$ por el origen ([las isoclinas de una ecuación homogénea son rayos](<Filippov — teoría.md#rayos-y-curvas-integrales-de-una-ecuación-homogénea>)).
2. **Isoclinas que son soluciones:** la pendiente $`\dfrac k2`$ de la recta es igual a $`k`$ solo si $`k=0`$: el eje $`y=0`$ es una solución. Las curvas cortan los demás rayos con más pendiente que estos (el doble).
3. **Segunda derivada:** $`y''=\dfrac{2y}{x^2}`$: convexas si $`y>0`$, cóncavas si $`y<0`$; no hay extremos salvo en el origen.
4. **Solución exacta:** $`\dfrac{dy}{y}=\dfrac{2\,dx}{x}`$, $`y=Cx^2`$; en la forma simétrica $`x\,dy-2y\,dx=0`$ también la recta $`x=0`$ es solución.

**Respuesta:** las parábolas $`y=Cx^2`$ (todas tangentes al eje $`Ox`$ en el origen) y la recta $`x=0`$ (figura).

**Comprobación.** $`x\cdot2Cx=2Cx^2`$. ✓

![isoclines-filippov-06.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-06.png)

## Problema 7

**Enunciado.** $`xy'+y=0`$.

**Solución.**
1. **Isoclinas:** $`-\dfrac yx=k`$, es decir, las rectas $`y=-kx`$ por el origen.
2. **Isoclinas que son soluciones:** la pendiente $`-k`$ de la recta es igual a $`k`$ solo si $`k=0`$: el eje $`y=0`$ es una solución. En los demás rayos la pendiente de la curva es la opuesta a la del rayo.
3. **Segunda derivada:** $`y''=\dfrac{2y}{x^2}`$: convexas por encima del eje $`Ox`$, cóncavas por debajo; sin extremos.
4. **Solución exacta:** $`x\,dy+y\,dx=d(xy)=0`$, $`xy=C`$; la recta $`x=0`$ también es solución.

**Respuesta:** las hipérbolas $`xy=C`$ (con los ejes de coordenadas como asíntotas) y los ejes $`y=0`$, $`x=0`$ (figura).

**Comprobación.** $`y=\dfrac Cx`$: $`xy'+y=-\dfrac Cx+\dfrac Cx=0`$. ✓

![isoclines-filippov-07.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-07.png)

## Problema 8

**Enunciado.** $`y'+y=(x-y')^3`$.

**Solución.**
1. **El campo está definido en todas partes.** Para $`x`$, $`y`$ fijos, la función $`p+y-(x-p)^3`$ es estrictamente creciente en $`p`$ (su derivada es $`1+3(x-p)^2>0`$) y toma todos los valores, así que la ecuación tiene exactamente una solución $`y'=p`$.
2. **Isoclinas** ([[Filippov — teoría#Campo de direcciones e isoclinas|para $`F(x,y,y')=0`$]]): $`k+y=(x-k)^3`$, es decir, las parábolas cúbicas $`y=(x-k)^3-k`$: la curva $`y=x^3`$ trasladada por el vector $`(k,-k)`$.
3. **Signo de $`y'`$.** La isoclina $`k=0`$ es la curva $`y=x^3`$. Por encima de ella $`y'<0`$, por debajo $`y'>0`$.
4. **Segunda derivada** ([[Filippov — teoría#Extremos y puntos de inflexión de las soluciones|para $`F(x,y,y')=0`$]]): derivando la ecuación, $`y''+y'=3(x-y')^2(1-y'')`$, luego $`y''=\dfrac{3(x-y')^2-y'}{1+3(x-y')^2}`$. En la curva $`y=x^3`$ se tiene $`y'=0`$ e $`y''=\dfrac{3x^2}{1+3x^2}>0`$ para $`x\neq0`$: mínimos; en $`O`$ $`y''=0`$, pero la solución también tiene allí un mínimo ($`y\approx\dfrac{x^4}{4}`$).
5. **Puntos de inflexión:** $`3(x-y')^2=y'`$. Con $`x-y'=q`$ se obtiene la curva paramétrica $`x=3q^2+q`$, $`y=q^3-3q^2`$ (dos ramas que salen del punto $`O`$ y van hacia abajo y a la derecha).
6. **Forma de las soluciones.** Las soluciones cortan la curva $`y=x^3`$ solo de arriba abajo, es decir, una vez: en el mínimo; cuando $`|x|\to\infty`$ crecen aproximadamente como $`\dfrac{x^2}{2}`$.

**Respuesta:** las isoclinas son $`y=(x-k)^3-k`$; cada solución tiene un único mínimo sobre la curva $`y=x^3`$ y crece en ambos extremos (figura).

**Comprobación.** En la curva $`y=(x-k)^3-k`$ con $`y'=k`$: $`k+(x-k)^3-k=(x-k)^3`$. ✓ La fórmula de $`y''`$ se comprueba por derivación implícita en sympy. ✓

![isoclines-filippov-08.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-08.png)

## Problema 9

**Enunciado.** $`y'=x-e^{y}`$.

**Solución.**
1. **Isoclinas:** $`x-e^{y}=k`$, es decir, las curvas logarítmicas $`y=\ln(x-k)`$, $`x>k`$: la curva $`y=\ln x`$ trasladada a lo largo del eje $`Ox`$.
2. **Signo de $`y'`$.** La isoclina $`k=0`$ es la curva $`y=\ln x`$. Por debajo de ella las soluciones crecen, por encima (y para todo $`x\le0`$) decrecen.
3. **Segunda derivada:** $`y''=1-e^{y}y'=1-e^{y}(x-e^{y})`$. En la curva $`y=\ln x`$ se tiene $`y''=1>0`$: solo mínimos. Puntos de inflexión: $`e^{y}(x-e^{y})=1`$, es decir, $`x=e^{y}+e^{-y}`$, una curva a la derecha de la recta $`x=2`$.
4. **En el infinito.** Cuando $`x\to+\infty`$ las soluciones se acercan por debajo a la curva $`y=\ln x`$. Hacia la izquierda: para $`y`$ grande la ecuación se parece a $`y'=-e^{y}`$, y la solución tiende a $`+\infty`$ para un $`x`$ finito (asíntota vertical).
5. **Solución exacta** (para comprobar el dibujo): el cambio $`u=e^{-y}`$ da la [ecuación lineal](<Filippov — teoría.md#ecuaciones-lineales-de-primer-orden>) $`u'=-e^{-y}y'=1-xu`$, de donde $`u=e^{-x^2/2}\left(C+\displaystyle\int_0^x e^{t^2/2}\,dt\right)`$ e $`y=-\ln u`$. La asíntota vertical está donde $`u=0`$.

**Respuesta:** las isoclinas son $`y=\ln(x-k)`$; cada solución baja desde una asíntota vertical, tiene un mínimo sobre la curva $`y=\ln x`$ y se acerca a ella por debajo cuando $`x\to+\infty`$; los puntos de inflexión están en la curva $`x=e^{y}+e^{-y}`$ (figura).

**Comprobación.** En la curva $`y=\ln(x-k)`$: $`f=x-(x-k)=k`$. ✓ Para la $`u`$ del paso 5: $`u'=-xu+1`$, e $`y'=-\dfrac{u'}{u}=x-\dfrac1u=x-e^{y}`$. ✓

![isoclines-filippov-09.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-09.png)

## Problema 10

**Enunciado.** $`y(y'+x)=1`$.

**Solución.**
1. **Isoclinas:** $`y'=\dfrac1y-x=k`$, es decir, las hipérbolas $`y=\dfrac{1}{x+k}`$: la hipérbola $`y=\dfrac1x`$ trasladada a lo largo del eje $`Ox`$.
2. **Una recta especial.** Sobre el eje $`Ox`$ el campo es vertical: en la forma simétrica $`y\,dy=(1-xy)\,dx`$, para $`y=0`$ resulta $`dx=0`$. Las curvas integrales llegan al eje $`Ox`$ con tangente vertical y pasan del semiplano superior al inferior dando la vuelta: cerca del eje $`x\approx x_0+\dfrac{y^2}{2}`$.
3. **Segunda derivada:** $`y''=-\dfrac{y'}{y^2}-1=-\dfrac{1/y-x}{y^2}-1`$. En la isoclina $`k=0`$ (la hipérbola $`y=\dfrac1x`$) $`y''=-1`$: solo máximos. Puntos de inflexión: $`\dfrac1y-x=-y^2`$, es decir, $`x=y^2+\dfrac1y`$.
4. **Comportamiento.** En el semiplano superior una solución empieza en el eje $`Ox`$, sube hasta un máximo en la rama $`y=\dfrac1x`$, $`x>0`$, y se acerca a esa rama por encima cuando $`x\to+\infty`$. En el semiplano inferior las soluciones bajan cuando $`|x|\to\infty`$, $`y\approx-\dfrac{x^2}{2}`$; las que cortan la rama $`y=\dfrac1x`$, $`x<0`$, tienen en ella un máximo.

**Respuesta:** las isoclinas son las hipérbolas $`y=\dfrac1{x+k}`$; las curvas integrales cortan el eje $`Ox`$ verticalmente, dando la vuelta; los máximos están en la hipérbola $`y=\dfrac1x`$; los puntos de inflexión, en la curva $`x=y^2+\dfrac1y`$ (figura).

**Comprobación.** En la hipérbola $`y=\dfrac{1}{x+k}`$ con $`y'=k`$: $`y(k+x)=1`$. ✓ En la curva $`x=y^2+\dfrac1y`$: $`-\dfrac{1/y-x}{y^2}-1=-\dfrac{-y^2}{y^2}-1=0`$. ✓

![isoclines-filippov-10.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-10.png)

## Problema 11

**Enunciado.** $`y'=\dfrac{y-3x}{x+3y}`$.

**Solución.**
1. **Tipo:** [ecuación homogénea](<Filippov — teoría.md#ecuaciones-homogéneas>), $`f(u)=\dfrac{u-3}{1+3u}`$, $`u=\dfrac yx`$. Las isoclinas son las rectas $`y=mx`$ con $`\dfrac{m-3}{1+3m}=k`$, es decir, $`y=\dfrac{k+3}{1-3k}\,x`$; $`k=0`$ da la recta $`y=3x`$ (extremos), $`k=\infty`$ la recta $`x+3y=0`$ (tangentes verticales).
2. **Ángulo con los rayos** ([fórmula para los rayos](<Filippov — teoría.md#rayos-y-curvas-integrales-de-una-ecuación-homogénea>)): $`\operatorname{tg}\theta=\dfrac{f(m)-m}{1+m\,f(m)}=\dfrac{-3(1+m^2)}{1+m^2}=-3`$, el mismo para todos los rayos. Las curvas que cortan todos los rayos con un ángulo constante son espirales logarítmicas.
3. **Solución exacta:** $`xu'=f(u)-u=-\dfrac{3(1+u^2)}{1+3u}`$, $`\dfrac{(1+3u)\,du}{1+u^2}=-\dfrac{3\,dx}{x}`$, $`\operatorname{arctg}u+\dfrac32\ln(1+u^2)=-3\ln|x|+C`$, es decir, $`\operatorname{arctg}\dfrac yx+\dfrac32\ln(x^2+y^2)=C`$. En coordenadas polares $`\varphi+3\ln r=C`$, $`r=Ce^{-\varphi/3}`$.

**Respuesta:** las espirales logarítmicas $`r=Ce^{-\varphi/3}`$, que se enrollan hacia el origen en sentido antihorario (figura).

**Comprobación.** $`d\left(\operatorname{arctg}\dfrac yx+\dfrac32\ln(x^2+y^2)\right)=\dfrac{x\,dy-y\,dx+3x\,dx+3y\,dy}{x^2+y^2}=\dfrac{(x+3y)\,dy-(y-3x)\,dx}{x^2+y^2}=0`$ en virtud de la ecuación. ✓

![isoclines-filippov-11.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-11.png)

## Problema 12

**Enunciado.** $`y'=\dfrac{y}{x+y}`$.

**Solución.**
1. **Isoclinas** (la ecuación es homogénea): $`y=mx`$, $`\dfrac{m}{1+m}=k`$, es decir, $`y=\dfrac{k}{1-k}\,x`$; $`k=0`$ da el eje $`y=0`$, $`k=1`$ el eje $`x=0`$, $`k=\infty`$ la recta $`x+y=0`$.
2. **Ángulo con los rayos:** $`\operatorname{tg}\theta=\dfrac{f(m)-m}{1+m\,f(m)}=-\dfrac{m^2}{1+m+m^2}\le0`$: las curvas giran en sentido horario respecto de los rayos; hay un solo rayo integral, el eje $`y=0`$ (que es solución).
3. **Segunda derivada:** $`y''=-\dfrac{y^2}{(x+y)^3}`$: convexas si $`x+y<0`$, cóncavas si $`x+y>0`$; sin puntos de inflexión.
4. **Solución exacta:** conviene $`x(y)`$: $`\dfrac{dx}{dy}=\dfrac{x+y}{y}=\dfrac xy+1`$ es una [ecuación lineal](<Filippov — teoría.md#ecuaciones-lineales-de-primer-orden>), $`x=y(\ln|y|+C)`$. Todas estas curvas son tangentes al eje $`Ox`$ en el origen ($`\dfrac{dx}{dy}\to-\infty`$ cuando $`y\to0`$).

**Respuesta:** $`x=y(\ln|y|+C)`$ e $`y=0`$ (figura).

**Comprobación.** $`x'_y=\ln|y|+C+1=\dfrac{x}{y}+1`$, es decir, $`y'=\dfrac{y}{x+y}`$. ✓

![isoclines-filippov-12.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-12.png)

## Problema 13

**Enunciado.** $`x^2+y^2y'=1`$.

**Solución.**
1. **Isoclinas:** $`y'=\dfrac{1-x^2}{y^2}=k`$, es decir, $`x^2+ky^2=1`$: elipses si $`k>0`$, hipérbolas si $`k<0`$, las rectas $`x=\pm1`$ si $`k=0`$. Todas las isoclinas pasan por los puntos $`(\pm1,0)`$.
2. **El signo de $`y'`$** es el de $`1-x^2`$: en la franja $`|x|<1`$ las soluciones crecen, fuera de ella decrecen. Sobre el eje $`Ox`$ el campo es vertical.
3. **Segunda derivada:** $`y''=-\dfrac{2x}{y^2}-\dfrac{2(1-x^2)^2}{y^5}`$. En la recta $`x=1`$ se tiene $`y''=-\dfrac{2}{y^2}<0`$: máximos; en la recta $`x=-1`$, mínimos. Los puntos de inflexión están en la curva $`xy^3+(1-x^2)^2=0`$ y en los puntos del eje $`Ox`$ (allí la tangente es vertical e $`y''`$ cambia de signo).
4. **Solución exacta** ([separación de variables](<Filippov — teoría.md#ecuaciones-de-variables-separables>)): $`y^2\,dy=(1-x^2)\,dx`$, $`y^3=3x-x^3+C`$.
5. **Puntos singulares** $`(\pm1,0)`$: en ellos la ecuación se cumple para cualquier $`y'`$. Por ellos pasan curvas con punta: $`y^3=-(x+1)^2(x-2)`$ (para $`C=2`$) e $`y^3=-(x-1)^2(x+2)`$ (para $`C=-2`$).

**Respuesta:** $`y=\sqrt[3]{3x-x^3+C}`$ (figura).

**Comprobación.** $`3y^2y'=3-3x^2`$, es decir, $`x^2+y^2y'=1`$. ✓

![isoclines-filippov-13.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-13.png)

## Problema 14

**Enunciado.** $`(x^2+y^2)\,y'=4x`$.

**Solución.**
1. **Isoclinas:** $`\dfrac{4x}{x^2+y^2}=k`$, es decir, las circunferencias $`\left(x-\dfrac2k\right)^2+y^2=\dfrac{4}{k^2}`$ que pasan por el origen, con centros en el eje $`Ox`$; $`k=0`$ da el eje $`x=0`$.
2. **El signo de $`y'`$** es el de $`x`$: a la izquierda las soluciones decrecen, a la derecha crecen, y tienen mínimos en el eje $`Oy`$.
3. **Segunda derivada:** $`y''=\dfrac{4(y^2-x^2)}{(x^2+y^2)^2}-\dfrac{32x^2y}{(x^2+y^2)^3}`$; en el eje $`Oy`$ $`y''=\dfrac{4}{y^2}>0`$ (mínimos); los puntos de inflexión están en la curva $`(y^2-x^2)(x^2+y^2)=8x^2y`$.
4. **Simetría:** $`f(-x,y)=-f(x,y)`$, así que junto con $`y=\varphi(x)`$ también $`y=\varphi(-x)`$ es solución: el dibujo es simétrico respecto del eje $`Oy`$. Cuando $`|x|\to\infty`$ se tiene $`y'\approx\dfrac4x`$, y las soluciones crecen despacio, como $`4\ln|x|`$.
5. **Solución exacta:** con $`t=x^2`$ la ecuación $`(t+y^2)\,dy=2\,dt`$ es [lineal](<Filippov — teoría.md#ecuaciones-lineales-de-primer-orden>) en $`t(y)`$: $`\dfrac{dt}{dy}-\dfrac t2=\dfrac{y^2}{2}`$, de donde $`t=Ce^{y/2}-y^2-4y-8`$, es decir, $`(x^2+y^2+4y+8)\,e^{-y/2}=C`$.

**Respuesta:** $`(x^2+y^2+4y+8)\,e^{-y/2}=C`$: curvas simétricas respecto del eje $`Oy`$ con un mínimo en él (figura).

**Comprobación.** Para $`U=(x^2+y^2+4y+8)e^{-y/2}`$: $`U'_x=2xe^{-y/2}`$, $`U'_y=-\dfrac12(x^2+y^2)e^{-y/2}`$; la ecuación $`U'_x\,dx+U'_y\,dy=0`$ equivale a $`(x^2+y^2)\,dy=4x\,dx`$. ✓

![isoclines-filippov-14.png](../../../diffeq/Источники/Рисунки/isoclines-filippov-14.png)

## Problema 15

**Enunciado.** Escribir la ecuación del lugar geométrico de los puntos $`(x,y)`$ que son máximos o mínimos de las soluciones de la ecuación $`y'=f(x,y)`$. ¿Cómo distinguir los máximos de los mínimos?

**Solución.**
1. En un extremo de una solución $`y'=0`$, e $`y'=f(x,y)`$, así que los extremos están en la isoclina $`f(x,y)=0`$.
2. A lo largo de una solución $`y''=f'_x+f\,f'_y`$ ([extremos e inflexiones](<Filippov — teoría.md#extremos-y-puntos-de-inflexión-de-las-soluciones>)); en la curva $`f=0`$ queda $`y''=f'_x`$.
3. Si $`f'_x<0`$, es un máximo; si $`f'_x>0`$, un mínimo. Sin derivadas: si al atravesar la curva $`f=0`$ de izquierda a derecha $`f`$ pasa de $`+`$ a $`-`$, es un máximo; de $`-`$ a $`+`$, un mínimo.
4. Si en un punto de la curva $`f=0`$ también $`f'_x=0`$, hacen falta derivadas de orden superior (así ocurre en el punto $`O`$ del problema 8). Si la curva $`f=0`$ es ella misma una solución (problemas 6, 7: $`y=0`$), no hay extremos sobre ella.

**Respuesta:** $`f(x,y)=0`$; máximo donde $`f'_x(x,y)<0`$, mínimo donde $`f'_x(x,y)>0`$.

**Comprobación.** Para $`y'=y-x^2`$ (problema 1): en $`y=x^2`$ se tiene $`y''=y-x^2-2x=-2x`$. ✓ Para $`y'=x-e^{y}`$ (problema 9): en $`y=\ln x`$ se tiene $`y''=1`$. ✓

## Problema 16

**Enunciado.** Escribir la ecuación del lugar geométrico de los puntos de inflexión de las gráficas de las soluciones de las ecuaciones…

El enunciado de la lista recibida se corta aquí; a continuación, la respuesta general y su aplicación a las ecuaciones de los problemas 1–14.

**Solución.**
1. En un punto de inflexión $`y''=0`$ y cambia de signo. A lo largo de una solución $`y''=f'_x+f\,f'_y`$, así que los puntos de inflexión están en la curva $`f'_x+f\,f'_y=0`$ ([extremos e inflexiones](<Filippov — teoría.md#extremos-y-puntos-de-inflexión-de-las-soluciones>)).
2. Si esa curva es ella misma una curva integral, no hay puntos de inflexión: las demás soluciones no la cortan, y sobre ella $`y''`$ no cambia de signo.
3. Para una ecuación $`F(x,y,y')=0`$ se usa $`-\dfrac{F'_x+F'_y\,y'}{F'_{y'}}`$ en lugar de $`f'_x+f\,f'_y`$.

| Problema | Ecuación | Curva de inflexión |
|---|---|---|
| 1 | $`y'=y-x^2`$ | $`y=x^2+2x`$ |
| 2 | $`2(y+y')=x+3`$ | ninguna: $`y=\dfrac x2+1`$ es ella misma solución |
| 3 | $`y'=\dfrac{x^2+y^2}{2}-1`$ | $`x+\dfrac{y(x^2+y^2-2)}{2}=0`$ |
| 4 | $`(y^2+1)\,y'=y-x`$ | $`(y-x)(1-y^2+2xy)=(1+y^2)^2`$ |
| 5 | $`yy'+x=0`$ | ninguna: $`y''=-\dfrac{x^2+y^2}{y^3}\neq0`$ |
| 6 | $`xy'=2y`$ | ninguna: $`y''=0`$ solo en la solución $`y=0`$ |
| 7 | $`xy'+y=0`$ | ninguna: $`y''=0`$ solo en la solución $`y=0`$ |
| 8 | $`y'+y=(x-y')^3`$ | $`3(x-y')^2=y'`$, es decir, $`x=3q^2+q`$, $`y=q^3-3q^2`$ |
| 9 | $`y'=x-e^{y}`$ | $`x=e^{y}+e^{-y}`$ |
| 10 | $`y(y'+x)=1`$ | $`x=y^2+\dfrac1y`$ |
| 11 | $`y'=\dfrac{y-3x}{x+3y}`$ | ninguna (espirales) |
| 12 | $`y'=\dfrac{y}{x+y}`$ | ninguna: $`y''=-\dfrac{y^2}{(x+y)^3}`$ |
| 13 | $`x^2+y^2y'=1`$ | $`xy^3+(1-x^2)^2=0`$ y los puntos del eje $`Ox`$ |
| 14 | $`(x^2+y^2)\,y'=4x`$ | $`(y^2-x^2)(x^2+y^2)=8x^2y`$ |

**Respuesta:** $`f'_x(x,y)+f(x,y)\,f'_y(x,y)=0`$ (los puntos donde esta magnitud cambia de signo); para las ecuaciones de los problemas 1–14, véase la tabla.

**Comprobación.** La fórmula general y las filas 1, 2, 9, 13 de la tabla están comprobadas con sympy: $`f'_x+f\,f'_y`$ se anula en las curvas indicadas. ✓
