---
id: practice-05
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Práctica 05 — Ecuaciones de Bernoulli

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 05 — Ecuaciones de Bernoulli.md`](<../../../diffeq/es/Práctica/Práctica 05 — Ecuaciones de Bernoulli.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).
>
> Este método **no forma parte del curso** — es un complemento para practicar.

Teoría: [Ecuación lineal de primer orden](<../Conceptos/Ecuación lineal de primer orden.md>), [Resolución de la ecuación lineal de primer orden](<../Conceptos/Resolución de la ecuación lineal de primer orden.md>).

La ecuación $`y'+p(x)y=q(x)y^{n}`$ ($`n\neq0,1`$) se vuelve lineal con el cambio $`z=y^{1-n}`$.

## Problema 5.1

Halle la solución general de $`y'+\dfrac{y}{x}=xy^{2}\ \ (x>0)`$.

**Respuesta:** $`y=\dfrac{1}{Cx-x^{2}}`$ y $`y\equiv0`$

<details>
<summary><b>Solución</b></summary>

1. Es una ecuación de Bernoulli; el cambio $`z=\dfrac1y`$ la convierte en lineal.
2. Obtenemos $`z'-\dfrac{z}{x}=-x`$.
3. Resolvemos la ecuación lineal: $`z=Cx-x^{2}`$.
4. Volvemos a $`y`$: $`y=\dfrac{1}{Cx-x^{2}}`$.
5. Al dividir pueden perderse soluciones; la comprobación muestra que $`y\equiv0`$ también es solución.

</details>

## Problema 5.2

Halle la solución general de $`y'-y=xy^{2}`$.

**Respuesta:** $`y=\dfrac{1}{Ce^{-x}+1-x}`$ y $`y\equiv0`$

<details>
<summary><b>Solución</b></summary>

1. Es una ecuación de Bernoulli; el cambio $`z=\dfrac1y`$ la convierte en lineal.
2. Obtenemos $`z'+z=-x`$.
3. Resolvemos la ecuación lineal: $`z=Ce^{-x}+1-x`$.
4. Volvemos a $`y`$: $`y=\dfrac{1}{Ce^{-x}+1-x}`$.
5. Al dividir pueden perderse soluciones; la comprobación muestra que $`y\equiv0`$ también es solución.

</details>

## Problema 5.3

Halle la solución general de $`y'+2y=e^{x}y^{2}`$.

**Respuesta:** $`y=\dfrac{1}{e^{x}+Ce^{2x}}`$ y $`y\equiv0`$

<details>
<summary><b>Solución</b></summary>

1. Es una ecuación de Bernoulli; el cambio $`z=\dfrac1y`$ la convierte en lineal.
2. Obtenemos $`z'-2z=-e^{x}`$.
3. Resolvemos la ecuación lineal: $`z=Ce^{2x}+e^{x}`$.
4. Volvemos a $`y`$: $`y=\dfrac{1}{e^{x}+Ce^{2x}}`$.
5. Al dividir pueden perderse soluciones; la comprobación muestra que $`y\equiv0`$ también es solución.

</details>

## Problema 5.4

Halle la solución general de $`y'=\dfrac{y}{x}+\sqrt{y}\ \ (x>0)`$.

**Respuesta:** $`y=(x+C\sqrt{x})^{2}`$ $`(x+C\sqrt x\ge0)`$ y $`y\equiv0`$

<details>
<summary><b>Solución</b></summary>

1. Es una ecuación de Bernoulli; el cambio $`z=\sqrt{y}`$ la convierte en lineal.
2. Obtenemos $`z'-\dfrac{z}{2x}=\dfrac12`$.
3. Resolvemos la ecuación lineal: $`z=x+C\sqrt{x}`$.
4. Volvemos a $`y`$: $`y=(x+C\sqrt{x})^{2}`$.
5. Al dividir pueden perderse soluciones; la comprobación muestra que $`y\equiv0`$ también es solución.

</details>

## Problema 5.5

Halle la solución general de $`xy'+y=y^{2}\ln x\ \ (x>0)`$.

**Respuesta:** $`y=\dfrac{1}{\ln x+1+Cx}`$ y $`y\equiv0`$

<details>
<summary><b>Solución</b></summary>

1. Es una ecuación de Bernoulli; el cambio $`z=\dfrac1y`$ la convierte en lineal.
2. Obtenemos $`z'-\dfrac{z}{x}=-\dfrac{\ln x}{x}`$.
3. Resolvemos la ecuación lineal: $`z=\ln x+1+Cx`$.
4. Volvemos a $`y`$: $`y=\dfrac{1}{\ln x+1+Cx}`$.
5. Al dividir pueden perderse soluciones; la comprobación muestra que $`y\equiv0`$ también es solución.

</details>
