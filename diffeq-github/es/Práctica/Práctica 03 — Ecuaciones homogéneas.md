---
id: practice-03
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Práctica 03 — Ecuaciones homogéneas

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 03 — Ecuaciones homogéneas.md`](<../../../diffeq/es/Práctica/Práctica 03 — Ecuaciones homogéneas.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).
>
> Este método **no forma parte del curso** — es un complemento para practicar.

Teoría: [Ecuación de variables separables](<../Conceptos/Ecuación de variables separables.md>), [Separación de variables](<../Conceptos/Separación de variables.md>).

Una ecuación de la forma $`y'=f(y/x)`$ se llama homogénea. El cambio $`y=ux`$ convierte una ecuación así en una ecuación de variables separables para $`u(x)`$.

## Problema 3.1

Halle la integral general de $`y'=\dfrac{y}{x}+\dfrac{x}{y}\ \ (x>0)`$.

**Respuesta:** $`y^{2}=2x^{2}(\ln x+C)`$

<details>
<summary><b>Solución</b></summary>

1. Hacemos el cambio: $`y=ux,\ y'=u+xu'`$.
2. Obtenemos $`xu'=\dfrac1u`$.
3. Separamos las variables: $`u\,du=\dfrac{dx}{x}`$.
4. Integramos: $`\dfrac{u^{2}}{2}=\ln x+C`$.
5. Volvemos a $`y`$: $`y^{2}=2x^{2}(\ln x+C)`$.

</details>

## Problema 3.2

Halle la solución general de $`(x+y)\,dx-x\,dy=0\ \ (x>0)`$.

**Respuesta:** $`y=x(\ln x+C)`$

<details>
<summary><b>Solución</b></summary>

1. Hacemos el cambio: $`y=ux,\ y'=u+xu'`$.
2. Obtenemos $`u+xu'=1+u,\ xu'=1`$.
3. Integramos: $`u=\ln x+C`$.
4. Volvemos a $`y`$: $`y=x(\ln x+C)`$.

</details>

## Problema 3.3

Halle la solución general de $`y'=\dfrac{y^{2}+xy}{x^{2}}\ \ (x>0)`$.

**Respuesta:** $`y=-\dfrac{x}{\ln x+C}`$ y $`y\equiv0`$

<details>
<summary><b>Solución</b></summary>

1. Hacemos el cambio: $`y=ux,\ y'=u+xu'`$.
2. Obtenemos $`xu'=u^{2}`$.
3. Separamos las variables: $`\dfrac{du}{u^{2}}=\dfrac{dx}{x}\quad(u\neq0)`$.
4. Integramos: $`-\dfrac1u=\ln x+C`$.
5. Volvemos a $`y`$: $`y=-\dfrac{x}{\ln x+C}`$.
6. Al dividir pueden perderse soluciones; la comprobación muestra que $`y\equiv0`$ también es solución.

</details>

## Problema 3.4

Halle la integral general de $`y'=\dfrac{x-y}{x+y}`$.

**Respuesta:** $`x^{2}-2xy-y^{2}=C`$

<details>
<summary><b>Solución</b></summary>

1. Hacemos el cambio: $`y=ux,\ y'=u+xu'`$.
2. Obtenemos $`xu'=\dfrac{1-2u-u^{2}}{1+u}`$.
3. Separamos las variables: $`\dfrac{(1+u)\,du}{1-2u-u^{2}}=\dfrac{dx}{x}`$.
4. Integramos: $`-\tfrac12\ln|1-2u-u^{2}|=\ln|x|+C_1`$.
5. Volvemos a $`y`$: $`x^{2}-2xy-y^{2}=C`$.

La misma ecuación puede escribirse como la ecuación exacta $`(y-x)\,dx+(x+y)\,dy=0`$.

</details>

## Problema 3.5

Halle la solución general de $`y'=e^{y/x}+\dfrac{y}{x}\ \ (x>0)`$.

**Respuesta:** $`y=-x\ln(C-\ln x)`$, $`\ln x<C`$

<details>
<summary><b>Solución</b></summary>

1. Hacemos el cambio: $`y=ux,\ y'=u+xu'`$.
2. Obtenemos $`xu'=e^{u}`$.
3. Separamos las variables: $`e^{-u}\,du=\dfrac{dx}{x}`$.
4. Integramos: $`-e^{-u}=\ln x-C`$.
5. Volvemos a $`y`$: $`y=-x\ln(C-\ln x)`$.

</details>
