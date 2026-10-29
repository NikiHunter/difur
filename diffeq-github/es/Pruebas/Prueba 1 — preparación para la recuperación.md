---
id: kr1-retake
type: test-guide
status: checked-with-sympy
tags:
- test
- added-by-claude
- ode/first-order
added_by: claude
---
# Prueba 1 — preparación para la recuperación

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Pruebas/Prueba 1 — preparación para la recuperación.md`](<../../../diffeq/es/Pruebas/Prueba 1 — preparación para la recuperación.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/Контрольные/КР1 — подготовка к пересдаче.md>) · [EN](<../../en/Tests/Test 1 — preparing for the retake.md>) · **ES**

> [!NOTE]
> **Guía de Claude — no procede de las clases**
>
> Qué evalúa la prueba 1, dónde se pierden más puntos y cómo no repetirlo en la recuperación. Versiones resueltas: [Prueba 1 — versión de demostración](<Prueba 1 — versión de demostración.md>), [Prueba 1 — variante 3](<Prueba 1 — variante 3.md>). Los ejemplos de abajo se escribieron para esta guía; cada respuesta está comprobada con sympy (`python3 scripts/check_solutions.py`).

## Cómo es la prueba

Cinco ejercicios de 4 puntos, uno por cada tipo de ecuación de primer orden:

| N.º | Tipo | Cómo reconocerlo | Qué hacer |
|---:|---|---|---|
| 1 | de variables separables | $`y'=f(x)g(y)`$ o $`M_1(x)M_2(y)\,dx+N_1(x)N_2(y)\,dy=0`$ | separar las variables e integrar |
| 2 | homogénea | $`y'=f\bigl(\tfrac yx\bigr)`$; en $`M\,dx+N\,dy=0`$ las funciones $`M`$, $`N`$ son homogéneas del mismo grado | cambio $`y=ux`$ |
| 3 | lineal o de Bernoulli | $`y'+p(x)y=q(x)`$, o $`q(x)y^n`$ a la derecha; a veces lineal en $`x(y)`$ | variación de la constante (Bernoulli: $`z=y^{1-n}`$) |
| 4 | exacta | $`M'_y=N'_x`$; si no, se busca $`\mu(x)`$ o $`\mu(y)`$ | hallar $`u`$ con $`du=M\,dx+N\,dy`$ |
| 5 | de Lagrange o de Clairaut | $`y=x\varphi(y')+\psi(y')`$; Clairaut cuando $`\varphi(p)=p`$ | $`y'=p`$, derivar respecto de $`x`$ |

Calificación: 4 — correcto; 3 — pequeños errores aritméticos; 2 — hay avances, pero la solución está incompleta; 0 — mal. De ahí la idea principal: **una solución completa vale tanto como una aritmética correcta**. Una solución perdida al dividir o una solución singular olvidada convierten un «4» en un «2».

## Lista de control para cada ejercicio

1. **El tipo.** Nómbrelo en la primera línea de la solución: así el corrector ve que el método se eligió a conciencia.
2. **Las divisiones.** Antes de cada división, escriba entre qué divide y compruebe si los ceros de esa expresión son soluciones ($`y=0`$, $`y=\pm1`$, $`x=0`$, $`u=u_0`$, $`p=p_0`$…).
3. **Valores absolutos y dominios.** $`\int\frac{dx}{x}=\ln|x|`$; al tomar exponenciales, el signo pasa a la constante. Si elevó al cuadrado o sacó una raíz, escriba la condición con la que la fórmula vale.
4. **La constante.** Vigile qué valores de $`C`$ se admiten ($`C\neq0`$, $`C>0`$); a veces una solución perdida queda incluida en la respuesta con $`C=0`$, y conviene decirlo.
5. **La respuesta.** Una integral general $`\Phi(x,y)=C`$ se acepta; no hace falta una $`y(x)`$ explícita. En un problema de Cauchy, halle $`C`$ y elija la rama correcta (el signo de la raíz, el intervalo).
6. **La comprobación.** Sustituya la respuesta en la ecuación (o derive la integral general). Son dos o tres líneas y detectan casi todos los errores aritméticos.

## Ejercicio 1 — ecuaciones de variables separables

Algoritmo: llevar la ecuación a la forma $`\dfrac{dy}{g(y)}=f(x)\,dx`$, integrar y después comprobar los ceros de $`g(y)`$ (y de los factores de $`dx`$, $`dy`$ en la forma simétrica). Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Separación de variables, Ecuación de variables separables.

Errores típicos: se pierde la solución $`g(y)=0`$; una integral de tabla mal hecha; en un problema de Cauchy no se elige la rama de la raíz; se olvida el valor absoluto dentro del logaritmo.

### Ejemplo 1.1

Resuelva la ecuación $`y'=2x\sqrt y`$.

**Respuesta:** $`y=\Bigl(\dfrac{x^2}{2}+C\Bigr)^2`$ para $`\dfrac{x^2}{2}+C\ge0`$; y también $`y=0`$.

<details>
<summary><b>Solución</b></summary>

1. $`y=0`$ es solución. Para $`y>0`$: $`\dfrac{dy}{\sqrt y}=2x\,dx`$, $`2\sqrt y=x^2+2C`$, $`\sqrt y=\dfrac{x^2}{2}+C`$.
2. Elevamos al cuadrado conservando la condición $`\dfrac{x^2}{2}+C\ge0`$: sin ella salen «soluciones» con $`y'=-2x\sqrt y`$.
3. Por cada punto del eje $`y=0`$ pasan tanto $`y=0`$ como curvas de la familia: la unicidad falla ($`f'_y=\dfrac{x}{\sqrt y}`$ no está acotada cuando $`y\to0`$), así que $`y=0`$ tiene que estar en la respuesta.

</details>

### Ejemplo 1.2

Resuelva el problema de Cauchy $`x(1+y^2)\,dx-y(1+x^2)\,dy=0`$, $`y(0)=1`$.

**Respuesta:** $`y=\sqrt{2x^2+1}`$.

<details>
<summary><b>Solución</b></summary>

1. $`\dfrac{x\,dx}{1+x^2}=\dfrac{y\,dy}{1+y^2}`$, $`\ln(1+x^2)=\ln(1+y^2)-\ln C`$, es decir, $`1+y^2=C(1+x^2)`$.
2. $`y(0)=1`$: $`2=C`$, $`y^2=2x^2+1`$.
3. La condición inicial elige la rama: $`y(0)=1>0`$, por tanto $`y=+\sqrt{2x^2+1}`$. La respuesta $`y^2=2x^2+1`$ estaría incompleta: contiene también la rama $`y=-\sqrt{2x^2+1}`$.

</details>

## Ejercicio 2 — ecuaciones homogéneas

Algoritmo: comprobar que $`f(tx,ty)=f(x,y)`$; cambio $`y=ux`$, $`y'=u+xu'`$; se obtiene la ecuación de variables separables $`xu'=g(u)-u`$. Las raíces de $`g(u)=u`$ dan soluciones rectas $`y=u_0x`$. Si la ecuación tiene términos independientes (como $`x+y-2`$), primero se traslada $`x=\xi+x_0`$, $`y=\eta+y_0`$ al punto de intersección de las rectas. Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Práctica 03 — Ecuaciones homogéneas.

Errores típicos: $`y'=u'`$ en lugar de $`u+xu'`$; se pierden las rectas $`y=u_0x`$; no se deshace el cambio $`u=y/x`$.

### Ejemplo 2.1

Resuelva la ecuación $`xy'=y+x\operatorname{tg}\dfrac yx`$.

**Respuesta:** $`\sin\dfrac yx=Cx`$.

<details>
<summary><b>Solución</b></summary>

1. $`y=ux`$: $`u+xu'=u+\operatorname{tg}u`$, $`xu'=\operatorname{tg}u`$, $`\dfrac{\cos u\,du}{\sin u}=\dfrac{dx}{x}`$.
2. $`\ln|\sin u|=\ln|x|+c`$, $`\sin u=Cx`$.
3. Las raíces de $`\operatorname{tg}u=0`$, es decir, $`u=\pi n`$, dan las rectas $`y=\pi nx`$; quedan incluidas en la respuesta con $`C=0`$, y conviene señalarlo.

</details>

### Ejemplo 2.2

Resuelva la ecuación $`y'=\dfrac{x+y}{x-y}`$.

**Respuesta:** $`\operatorname{arctg}\dfrac yx=\ln\sqrt{x^2+y^2}+C`$ (en coordenadas polares, las espirales logarítmicas $`r=Ce^{\varphi}`$).

<details>
<summary><b>Solución</b></summary>

1. $`y=ux`$: $`u+xu'=\dfrac{1+u}{1-u}`$, $`xu'=\dfrac{1+u^2}{1-u}`$.
2. $`\dfrac{(1-u)\,du}{1+u^2}=\dfrac{dx}{x}`$: $`\operatorname{arctg}u-\dfrac12\ln(1+u^2)=\ln|x|+C`$.
3. $`\dfrac12\ln(1+u^2)+\ln|x|=\ln\sqrt{x^2+y^2}`$, de donde la respuesta. No se pierde nada: $`1+u^2\neq0`$.

</details>

## Ejercicio 3 — ecuaciones lineales y de Bernoulli

Algoritmo: escribir $`y'+p(x)y=q(x)`$; resolver la homogénea $`y=Ce^{-\int p\,dx}`$; variar $`C=C(x)`$ (o buscar $`y=uv`$). Bernoulli $`y'+py=qy^n`$: dividir entre $`y^n`$, $`z=y^{1-n}`$, más la solución $`y=0`$ para $`n>0`$. Si $`x`$ entra linealmente y $`y`$ no, se resuelve respecto de $`x(y)`$. Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Resolución de la ecuación lineal de primer orden, Práctica 05 — Ecuaciones de Bernoulli.

Errores típicos: no ver que la ecuación es lineal en $`x(y)`$; perder $`y=0`$ en una ecuación de Bernoulli; en la variación no se cancelan los términos con $`C(x)`$, lo que indica un error en la solución homogénea.

### Ejemplo 3.1

Resuelva la ecuación $`y'+\dfrac yx=xy^2`$.

**Respuesta:** $`y=\dfrac{1}{x(C-x)}`$; y también $`y=0`$.

<details>
<summary><b>Solución</b></summary>

1. Bernoulli con $`n=2`$; $`y=0`$ es solución. Si no, dividimos entre $`y^2`$ y ponemos $`z=\dfrac1y`$, $`z'=-\dfrac{y'}{y^2}`$: $`-z'+\dfrac zx=x`$, es decir, $`z'-\dfrac zx=-x`$.
2. Homogénea: $`z=Cx`$. Variación: $`C'x=-x`$, $`C=-x+C_1`$, $`z=x(C_1-x)`$.
3. $`y=\dfrac1z`$.

</details>

### Ejemplo 3.2

Resuelva la ecuación $`(x+y^2)\,y'=y`$.

**Respuesta:** $`x=y^2+Cy`$; y también $`y=0`$.

<details>
<summary><b>Solución</b></summary>

1. Respecto de $`y`$ la ecuación no es lineal, pero $`\dfrac{dx}{dy}=\dfrac{x+y^2}{y}`$, es decir, $`x'-\dfrac xy=y`$, es lineal en $`x(y)`$.
2. Homogénea: $`x=Cy`$. Variación: $`C'y=y`$, $`C=y+C_1`$, $`x=y^2+C_1y`$.
3. Al pasar a $`\dfrac{dx}{dy}`$ dividimos entre $`y`$: la recta $`y=0`$ también es solución ($`y'=0`$, $`x\cdot0=0`$).

</details>

## Ejercicio 4 — ecuaciones exactas

Algoritmo: comprobar $`M'_y=N'_x`$; hallar $`u=\int M\,dx+\varphi(y)`$ (o $`\int N\,dy+\varphi(x)`$), elegir $`\varphi`$ con la segunda condición; la respuesta es $`u=C`$. Si el criterio no se cumple: $`\dfrac{M'_y-N'_x}{N}=h(x)\Rightarrow\mu=e^{\int h\,dx}`$; $`\dfrac{N'_x-M'_y}{M}=h(y)\Rightarrow\mu=e^{\int h\,dy}`$. Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Criterio de ecuación exacta, Resolución de la ecuación exacta, Método del factor integrante.

Errores típicos: se olvida la función $`\varphi`$; se escribe como respuesta $`u`$ sin «$`=C`$»; se pierden soluciones donde $`\mu`$ no está definido ($`y=0`$ para $`\mu=1/y^2`$).

### Ejemplo 4.1

Resuelva la ecuación $`(2xy+3)\,dx+(x^2-4y)\,dy=0`$.

**Respuesta:** $`x^2y+3x-2y^2=C`$.

<details>
<summary><b>Solución</b></summary>

1. $`M'_y=2x=N'_x`$: la ecuación es exacta.
2. $`u=\int(2xy+3)\,dx=x^2y+3x+\varphi(y)`$; $`u'_y=x^2+\varphi'=x^2-4y`$, $`\varphi=-2y^2`$.

</details>

### Ejemplo 4.2

Resuelva la ecuación $`(y+xy^2)\,dx-x\,dy=0`$.

**Respuesta:** $`\dfrac xy+\dfrac{x^2}{2}=C`$; y también $`y=0`$.

<details>
<summary><b>Solución</b></summary>

1. $`M'_y=1+2xy`$, $`N'_x=-1`$: el criterio no se cumple. $`\dfrac{N'_x-M'_y}{M}=\dfrac{-2-2xy}{y(1+xy)}=-\dfrac2y`$ solo depende de $`y`$: $`\mu=e^{-2\ln|y|}=\dfrac1{y^2}`$.
2. $`\Bigl(\dfrac1y+x\Bigr)dx-\dfrac{x}{y^2}\,dy=0`$, $`u=\dfrac xy+\dfrac{x^2}{2}`$.
3. $`\mu`$ no está definido para $`y=0`$, y $`y=0`$ es solución de la ecuación original ($`dy=0`$, $`M=0`$). Sin ella la respuesta está incompleta.

</details>

## Ejercicio 5 — ecuaciones de Lagrange y de Clairaut

Algoritmo: $`y'=p`$, $`y=x\varphi(p)+\psi(p)`$; derivamos respecto de $`x`$: $`p=\varphi(p)+\bigl(x\varphi'(p)+\psi'(p)\bigr)\dfrac{dp}{dx}`$. Para $`x(p)`$ es una ecuación lineal; la respuesta es paramétrica: $`x=x(p,C)`$, $`y=x\varphi(p)+\psi(p)`$. Aparte, las raíces de $`p=\varphi(p)`$ (rectas). Clairaut ($`\varphi(p)=p`$): la solución general es $`y=Cx+\psi(C)`$, la singular sale de $`x+\psi'(p)=0`$.

Errores típicos: un error al derivar respecto de $`x`$ (se olvida el factor $`\frac{dp}{dx}`$); no se halla la solución singular de una ecuación de Clairaut; se pierden las rectas que salen de $`p=\varphi(p)`$.

### Ejemplo 5.1

Resuelva la ecuación $`y=xy'+\dfrac{1}{y'}`$.

**Respuesta:** $`y=Cx+\dfrac1C`$; la solución singular $`y^2=4x`$.

<details>
<summary><b>Solución</b></summary>

1. Clairaut con $`\psi(p)=\dfrac1p`$: la solución general es $`y=Cx+\dfrac1C`$.
2. $`x+\psi'(p)=x-\dfrac1{p^2}=0`$: $`p=\pm\dfrac1{\sqrt x}`$, $`y=xp+\dfrac1p=\pm2\sqrt x`$, es decir, $`y^2=4x`$, la envolvente de las rectas de la familia.

</details>

### Ejemplo 5.2

Resuelva la ecuación $`y=2xy'-y'^2`$.

**Respuesta:** $`x=\dfrac{C}{p^2}+\dfrac{2p}{3}`$, $`y=\dfrac{2C}{p}+\dfrac{p^2}{3}`$; y también $`y=0`$.

<details>
<summary><b>Solución</b></summary>

1. Lagrange con $`\varphi(p)=2p`$, $`\psi(p)=-p^2`$. Derivamos: $`p=2p+(2x-2p)\dfrac{dp}{dx}`$, es decir, $`-p=2(x-p)\dfrac{dp}{dx}`$.
2. $`p=\varphi(p)\iff p=0`$: la recta $`y=0`$ es solución.
3. Para $`p\neq0`$: $`\dfrac{dx}{dp}=-\dfrac{2x}{p}+2`$ es lineal en $`x`$; $`x=\dfrac{C}{p^2}+\dfrac{2p}{3}`$, y $`y=2xp-p^2=\dfrac{2C}{p}+\dfrac{p^2}{3}`$.
4. $`y=0`$ no es una solución singular: por el punto $`(x_0,0)`$ pasa otra curva de la familia, pero con otra pendiente $`p=2x_0`$, así que no hay tangencia (salvo en el punto $`x_0=0`$).

</details>

## Dónde practicar más

- Las tareas individuales resueltas: [Tarea 2](<../Tareas/Tarea 02 — Ecuaciones de variables separables.md>), [Tarea 3](<../Tareas/Tarea 03 — Ecuaciones homogéneas.md>), [Tarea 4](<../Tareas/Tarea 04 — Ecuaciones lineales de primer orden.md>), [Tarea 5](<../Tareas/Tarea 05 — Ecuaciones exactas.md>), [Tarea 6](<../Tareas/Tarea 06 — Factor integrante.md>), [Tarea 7](<../Tareas/Tarea 07 — Ecuaciones de Lagrange y Clairaut.md>), 10 problemas de cada tipo.
- El libro de problemas de Filippov con soluciones paso a paso enlazadas con la teoría: [Filippov — índice](<../Filippov/Filippov — índice.md>): ecuaciones de variables separables, homogéneas y lineales, ecuaciones de Bernoulli y de Riccati, ecuaciones exactas, factor integrante.
- [La sección de práctica de la base de conocimientos del curso](https://github.com/NikiHunter/difur): temas 1–7, con respuestas y soluciones plegadas; las figuras de isoclinas están en el tema 1.
- Un ensayo cronometrado: resuelva la variante 3 sin mirar, en el tiempo de la prueba, y luego compare con [Prueba 1 — variante 3](<Prueba 1 — variante 3.md>) usando la lista de control de arriba.
