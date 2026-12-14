---
id: kr1-demo
type: test
status: checked-with-sympy
tags:
- test
- added-by-claude
- ode/first-order
added_by: claude
---
# Prueba 1 — versión de demostración

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Pruebas/Prueba 1 — versión de demostración.md`](<../../../diffeq/es/Pruebas/Prueba 1 — versión de demostración.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/Контрольные/КР1 — демоверсия.md>) · [EN](<../../en/Tests/Test 1 — demo version.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> La versión de demostración de la prueba 1 «Ecuaciones diferenciales de primer orden»: 5 ejercicios de 4 puntos cada uno. Cada respuesta está comprobada con sympy sustituyéndola en la ecuación (`python3 scripts/check_solutions.py`). Las figuras se dibujan con [`scripts/build_figures.py`](https://github.com/NikiHunter/difur/blob/tasks/scripts/build_figures.py): los trazos grises son el campo de direcciones, las líneas de color son las isoclinas $`f(x,y)=k`$ (azules $`k<0`$, grises $`k=0`$, rojas $`k>0`$), las negras son las curvas integrales halladas, y una línea discontinua es una isoclina o una recta que es a la vez curva integral.

Cada ejercicio vale hasta 4 puntos. Se asignan 0 por una solución incorrecta o ausente, 1 por indicar solo la idea, 2 por un avance parcial, 3 por errores menores o falta de comprobación y 4 por una solución correcta y comprobada. Fuente: criterios de la RUDN, semestre 3, 2026–2027, p. 12.

Véase también: [Prueba 1 — variante 3](<Prueba 1 — variante 3.md>), [Prueba 1 — preparación para la recuperación](<Prueba 1 — preparación para la recuperación.md>).

## Ejercicio 1

**Enunciado.** Resuelva la ecuación de variables separables $`x\,dy-\sqrt{y^2+9}\,dx=0`$.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Ecuación de variables separables, Separación de variables.

**Solución.**
1. Dividimos entre $`x\sqrt{y^2+9}`$ (para $`x\neq0`$; la raíz $`\sqrt{y^2+9}\ge3`$ no se anula): $`\dfrac{dy}{\sqrt{y^2+9}}=\dfrac{dx}{x}`$.
2. Integramos (el «logaritmo largo»): $`\ln\bigl(y+\sqrt{y^2+9}\bigr)=\ln|x|+c`$. A la izquierda no hace falta el valor absoluto: $`y+\sqrt{y^2+9}>0`$ para todo $`y`$.
3. Tomamos exponenciales: $`y+\sqrt{y^2+9}=Cx`$, donde $`C\neq0`$ y $`Cx>0`$ (el signo de $`C`$ absorbe el valor absoluto $`|x|`$).
4. Despejamos $`y`$: $`\sqrt{y^2+9}=Cx-y\ \Rightarrow\ y^2+9=C^2x^2-2Cxy+y^2\ \Rightarrow\ y=\dfrac{Cx}{2}-\dfrac{9}{2Cx}`$.
5. Soluciones perdidas. Dividimos entre $`x`$: la recta $`x=0`$ cumple la ecuación en forma simétrica ($`dx=0`$, $`x\,dy=0`$), así que es una curva integral. Dividimos entre $`\sqrt{y^2+9}\neq0`$, lo que no pierde nada.

**Respuesta:** $`y+\sqrt{y^2+9}=Cx`$, es decir, $`y=\dfrac{Cx}{2}-\dfrac{9}{2Cx}`$ ($`C\neq0`$, $`Cx>0`$); y también $`x=0`$.

**Comprobación.** $`y'=\dfrac C2+\dfrac{9}{2Cx^2}`$, por tanto $`xy'=\dfrac{Cx}{2}+\dfrac{9}{2Cx}`$. Por otro lado, $`y^2+9=\Bigl(\dfrac{Cx}{2}-\dfrac{9}{2Cx}\Bigr)^2+9=\Bigl(\dfrac{Cx}{2}+\dfrac{9}{2Cx}\Bigr)^2`$, y para $`Cx>0`$ obtenemos $`\sqrt{y^2+9}=\dfrac{Cx}{2}+\dfrac{9}{2Cx}=xy'`$. ✓

> [!WARNING]
> **Qué hay que vigilar**
>
> - La integral $`\displaystyle\int\frac{dy}{\sqrt{y^2+a^2}}=\ln\bigl|y+\sqrt{y^2+a^2}\bigr|+C`$ hay que saberla de memoria.
> - No olvidar $`x=0`$: en la forma simétrica $`x\,dy-\sqrt{y^2+9}\,dx=0`$ esta recta es solución.
> - Al elevar al cuadrado aparece la condición $`Cx-y\ge0`$, es decir, $`Cx>0`$. Sin ella la fórmula $`y=\frac{Cx}{2}-\frac{9}{2Cx}`$ describe también ramas de la ecuación $`x\,dy+\sqrt{y^2+9}\,dx=0`$ (con el otro signo).

![isoclines-kr1-demo-1.png](../../../diffeq/Источники/Рисунки/isoclines-kr1-demo-1.png)

Las isoclinas $`\dfrac{\sqrt{y^2+9}}{x}=k`$ son ramas de las hipérbolas $`k^2x^2-y^2=9`$ (para $`kx>0`$); la línea discontinua es la recta integral $`x=0`$.

## Ejercicio 2

**Enunciado.** Resuelva la ecuación homogénea $`xy'=y-xe^{y/x}`$.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Práctica 03 — Ecuaciones homogéneas (este tema no está en las clases).

**Solución.**
1. $`y'=\dfrac yx-e^{y/x}`$: el segundo miembro solo depende de $`\dfrac yx`$, la ecuación es homogénea. Cambio $`y=ux`$, $`y'=u+xu'`$.
2. $`u+xu'=u-e^{u}\ \Rightarrow\ xu'=-e^{u}\ \Rightarrow\ e^{-u}\,du=-\dfrac{dx}{x}`$.
3. Integramos: $`-e^{-u}=-\ln|x|-C`$, es decir, $`e^{-u}=\ln|x|+C`$.
4. $`u=-\ln\bigl(C+\ln|x|\bigr)`$, $`y=ux=-x\ln\bigl(C+\ln|x|\bigr)`$.
5. No se pierde nada: dividimos entre $`e^{u}\neq0`$; para $`x=0`$ el segundo miembro no está definido.

**Respuesta:** $`e^{-y/x}=\ln|x|+C`$, es decir, $`y=-x\ln\bigl(C+\ln|x|\bigr)`$ (donde $`C+\ln|x|>0`$).

**Comprobación.** $`y'=-\ln\bigl(C+\ln|x|\bigr)-x\cdot\dfrac{1/x}{C+\ln|x|}=-\ln\bigl(C+\ln|x|\bigr)-\dfrac{1}{C+\ln|x|}`$. Como $`e^{y/x}=\dfrac{1}{C+\ln|x|}`$, se obtiene $`xy'=y-xe^{y/x}`$. ✓

> [!WARNING]
> **Qué hay que vigilar**
>
> - Tras el cambio $`y=ux`$ los términos $`u`$ de ambos lados se cancelan; si no se cancelan, hay un error en $`y'=u+xu'`$.
> - $`(\ln|x|)'=\dfrac1x`$ también para $`x<0`$, por eso la respuesta lleva $`\ln|x|`$ y no $`\ln x`$.
> - La respuesta puede quedar implícita, $`e^{-y/x}=\ln|x|+C`$: es la integral general.

![isoclines-kr1-demo-2.png](../../../diffeq/Источники/Рисунки/isoclines-kr1-demo-2.png)

Las isoclinas $`u-e^{u}=k`$ ($`u=y/x`$) son pares de semirrectas $`y=ux`$. Como $`u-e^{u}\le-1`$, el campo decrece en todas partes, y la isoclina $`k=-1`$ es el eje $`y=0`$ (que no es solución).

## Ejercicio 3

**Enunciado.** Resuelva la ecuación $`y'-y\operatorname{tg}x=y^4\cos x`$.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Ecuación lineal de primer orden, Resolución de la ecuación lineal de primer orden, Práctica 05 — Ecuaciones de Bernoulli.

**Solución.**
1. No es una ecuación lineal, sino una **ecuación de Bernoulli** $`y'+p(x)y=q(x)y^n`$ con $`n=4`$; un cambio de variable la reduce a una lineal. Anotamos de inmediato la solución $`y=0`$.
2. Para $`y\neq0`$ dividimos entre $`y^4`$: $`y^{-4}y'-y^{-3}\operatorname{tg}x=\cos x`$. Cambio $`z=y^{-3}`$, $`z'=-3y^{-4}y'`$: $`-\dfrac{z'}{3}-z\operatorname{tg}x=\cos x`$, es decir, $`z'+3z\operatorname{tg}x=-3\cos x`$.
3. La ecuación homogénea: $`\dfrac{dz}{z}=-3\operatorname{tg}x\,dx`$, $`\ln|z|=3\ln|\cos x|+c`$, $`z=C\cos^3x`$.
4. Variación de la constante: $`z=C(x)\cos^3x`$, $`C'\cos^3x=-3\cos x`$, $`C'=-\dfrac{3}{\cos^2x}`$, $`C=-3\operatorname{tg}x+C_1`$.
5. $`z=\cos^3x\,(C_1-3\operatorname{tg}x)`$, y $`y^{-3}=z`$.

**Respuesta:** $`\dfrac{1}{y^3}=\cos^3x\,(C-3\operatorname{tg}x)`$, es decir, $`y=\dfrac{1}{\cos x\,\sqrt[3]{C-3\operatorname{tg}x}}`$; y también $`y=0`$.

**Comprobación.** Sea $`w=C-3\operatorname{tg}x`$, $`y=\dfrac{w^{-1/3}}{\cos x}`$. Entonces $`y'=\dfrac{\sin x}{\cos^2x}\,w^{-1/3}+\dfrac{1}{\cos x}\Bigl(-\dfrac13\Bigr)w^{-4/3}\Bigl(-\dfrac{3}{\cos^2x}\Bigr)=y\operatorname{tg}x+\dfrac{w^{-4/3}}{\cos^3x}`$, y $`y^4\cos x=\dfrac{w^{-4/3}}{\cos^4x}\cos x=\dfrac{w^{-4/3}}{\cos^3x}`$. ✓ Para $`y=0`$: $`0=0`$. ✓

> [!WARNING]
> **Qué hay que vigilar**
>
> - Reconocer la ecuación de Bernoulli por el factor $`y^n`$ del segundo miembro; cambio $`z=y^{1-n}`$.
> - La solución $`y=0`$ se pierde al dividir entre $`y^4`$: hay que añadirla a la respuesta.
> - $`\int\operatorname{tg}x\,dx=-\ln|\cos x|+C`$; el signo aquí es un error aritmético frecuente.

![isoclines-kr1-demo-3.png](../../../diffeq/Источники/Рисунки/isoclines-kr1-demo-3.png)

La isoclina $`k=0`$ consta del eje $`y=0`$ (discontinuo: también es curva integral) y de la curva $`y^3=-\dfrac{\sin x}{\cos^2x}`$.

## Ejercicio 4

**Enunciado.** Resuelva la ecuación exacta $`\left(1+y^2\sin 2x\right)dx-2y\cos^2x\,dy=0`$.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Ecuación exacta, Criterio de ecuación exacta, Resolución de la ecuación exacta.

**Solución.**
1. $`M=1+y^2\sin2x`$, $`N=-2y\cos^2x`$. El criterio: $`M'_y=2y\sin2x`$, $`N'_x=-2y\cdot2\cos x\cdot(-\sin x)=2y\sin2x`$ son iguales.
2. Buscamos $`u`$ con $`u'_x=M`$, $`u'_y=N`$. Es más fácil integrar $`N`$ respecto de $`y`$: $`u=-y^2\cos^2x+\varphi(x)`$.
3. $`u'_x=y^2\cdot2\cos x\sin x+\varphi'(x)=y^2\sin2x+\varphi'(x)`$; igualamos a $`M`$: $`\varphi'(x)=1`$, $`\varphi=x`$.
4. $`u=x-y^2\cos^2x`$.

**Respuesta:** $`x-y^2\cos^2x=C`$.

**Comprobación.** $`u'_x=1+y^2\sin2x=M`$, $`u'_y=-2y\cos^2x=N`$. ✓

> [!WARNING]
> **Qué hay que vigilar**
>
> - $`(\cos^2x)'=-\sin2x`$: este signo decide si se cumple el criterio.
> - No olvidar la «constante» $`\varphi(x)`$ y hallarla de la segunda condición.
> - La respuesta es $`u(x,y)=C`$, no $`u(x,y)`$.

![isoclines-kr1-demo-4.png](../../../diffeq/Источники/Рисунки/isoclines-kr1-demo-4.png)

Las curvas integrales son las curvas de nivel $`x-y^2\cos^2x=C`$; sobre el eje $`y=0`$ el campo es vertical.

## Ejercicio 5

**Enunciado.** Resuelva la ecuación de Lagrange $`y=xy'^2+y'^2`$.

**Solución.**
1. $`y'=p`$: $`y=(x+1)p^2`$ es una ecuación de Lagrange $`y=x\varphi(p)+\psi(p)`$ con $`\varphi(p)=\psi(p)=p^2`$.
2. Derivamos respecto de $`x`$, recordando que $`dy=p\,dx`$: $`p=p^2+2(x+1)p\,\dfrac{dp}{dx}`$, es decir, $`p(1-p)=2(x+1)p\,\dfrac{dp}{dx}`$.
3. Las raíces de $`p-\varphi(p)=p-p^2=0`$ dan las soluciones $`p=\mathrm{const}`$: $`p=0\Rightarrow y=0`$; $`p=1\Rightarrow y=x+1`$. Ambas se comprueban sustituyendo.
4. Para $`p\neq0,1`$: $`\dfrac{dx}{x+1}=\dfrac{2\,dp}{1-p}`$, $`\ln|x+1|=-2\ln|1-p|+c`$, es decir, $`(x+1)(1-p)^2=C`$.
5. Eliminamos $`p`$. Para $`x>-1`$, $`C=c^2`$: $`1-p=\pm\dfrac{c}{\sqrt{x+1}}`$, $`y=(x+1)p^2=\bigl(\sqrt{x+1}\mp c\bigr)^2`$; uniendo los signos, $`y=\bigl(\sqrt{x+1}+C\bigr)^2`$. Con $`C=0`$ es $`y=x+1`$. Para $`x<-1`$ se obtiene del mismo modo $`y=-\bigl(\sqrt{-x-1}+C\bigr)^2`$.
6. $`y=0`$ es una solución singular: no está en la fórmula general, y en cada punto $`(x_0,0)`$ la toca la curva de la familia con $`C=-\sqrt{x_0+1}`$ (que tiene $`y=y'=0`$ en ese punto).

**Respuesta:** $`y=\bigl(\sqrt{x+1}+C\bigr)^2`$ para $`x>-1`$ y $`y=-\bigl(\sqrt{-x-1}+C\bigr)^2`$ para $`x<-1`$; la solución singular $`y=0`$. En forma paramétrica: $`x=\dfrac{C}{(1-p)^2}-1`$, $`y=(x+1)p^2`$.

**Comprobación.** $`y=\bigl(\sqrt{x+1}+C\bigr)^2`$: $`y'=\dfrac{\sqrt{x+1}+C}{\sqrt{x+1}}`$, $`(x+1)y'^2=\bigl(\sqrt{x+1}+C\bigr)^2=y`$. ✓ $`y=0`$: $`0=0`$. ✓

> [!WARNING]
> **Qué hay que vigilar**
>
> - Hay que derivar toda la ecuación $`y=x\varphi(p)+\psi(p)`$, sustituyendo $`y'`$ por $`p`$ y recordando que $`p`$ es función de $`x`$.
> - Las soluciones $`p=\mathrm{const}`$ de $`p=\varphi(p)`$ se pierden al dividir entre $`p-\varphi(p)`$: hay que hallarlas y comprobarlas.
> - En general la ecuación para $`x(p)`$ es lineal; aquí además es de variables separables. Si $`p`$ no se puede eliminar, una respuesta paramétrica también cuenta.
