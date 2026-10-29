---
id: practice-04
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Práctica 04 — Ecuaciones lineales de primer orden

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 04 — Ecuaciones lineales de primer orden.md`](<../../../diffeq/es/Práctica/Práctica 04 — Ecuaciones lineales de primer orden.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [Ecuación lineal de primer orden](<../Conceptos/Ecuación lineal de primer orden.md>), [Resolución de la ecuación lineal de primer orden](<../Conceptos/Resolución de la ecuación lineal de primer orden.md>).

## Problema 4.1

Halle la solución general de $`y'+2y=4x`$.

**Respuesta:** $`y=Ce^{-2x}+2x-1`$

<details>
<summary><b>Solución</b></summary>

1. Escribimos la ecuación en la forma $`y'=p(x)y+q(x)`$: $`p=-2,\ q=4x`$.
2. Sustitución $`y=u\,v`$ con $`v'=pv`$: $`v=e^{-2x}`$.
3. Entonces $`u'v=q`$: $`u=\int4xe^{2x}dx=(2x-1)e^{2x}+C`$.
4. Obtenemos $`y=Ce^{-2x}+2x-1`$.

</details>

## Problema 4.2

Halle la solución general de $`y'-\dfrac{y}{x}=x^{2}\ \ (x>0)`$.

**Respuesta:** $`y=\dfrac{x^{3}}{2}+Cx`$

<details>
<summary><b>Solución</b></summary>

1. Escribimos la ecuación en la forma $`y'=p(x)y+q(x)`$: $`p=\dfrac1x,\ q=x^{2}`$.
2. Sustitución $`y=u\,v`$ con $`v'=pv`$: $`v=x`$.
3. Entonces $`u'v=q`$: $`u=\int x\,dx=\dfrac{x^{2}}{2}+C`$.
4. Obtenemos $`y=\dfrac{x^{3}}{2}+Cx`$.

</details>

## Problema 4.3

Resuelva el problema de Cauchy $`y'+y\tan x=\cos x\ \ \bigl(|x|<\tfrac{\pi}{2}\bigr)`$, $`y(0)=0`$.

**Respuesta:** $`y=x\cos x`$

<details>
<summary><b>Solución</b></summary>

1. Escribimos la ecuación en la forma $`y'=p(x)y+q(x)`$: $`p=-\tan x,\ q=\cos x`$.
2. Sustitución $`y=u\,v`$ con $`v'=pv`$: $`v=\cos x`$.
3. Entonces $`u'v=q`$: $`u=\int dx=x+C`$.
4. Obtenemos $`y=(x+C)\cos x`$.
5. De la condición inicial: $`C=0`$.

</details>

## Problema 4.4

Resuelva el problema de Cauchy $`y'=y+e^{x}`$, $`y(0)=1`$.

**Respuesta:** $`y=(x+1)e^{x}`$

<details>
<summary><b>Solución</b></summary>

1. Escribimos la ecuación en la forma $`y'=p(x)y+q(x)`$: $`p=1,\ q=e^{x}`$.
2. Sustitución $`y=u\,v`$ con $`v'=pv`$: $`v=e^{x}`$.
3. Entonces $`u'v=q`$: $`u=x+C`$.
4. De la condición inicial: $`C=1`$.
5. Obtenemos $`y=(x+1)e^{x}`$.

</details>

## Problema 4.5

Halle la solución general de $`xy'+y=\sin x\ \ (x>0)`$.

**Respuesta:** $`y=\dfrac{C-\cos x}{x}`$

<details>
<summary><b>Solución</b></summary>

1. Escribimos la ecuación en la forma $`y'=p(x)y+q(x)`$: $`p=-\dfrac1x,\ q=\dfrac{\sin x}{x}`$.
2. Sustitución $`y=u\,v`$ con $`v'=pv`$: $`v=\dfrac1x`$.
3. Entonces $`u'v=q`$: $`u=\int\sin x\,dx=C-\cos x`$.
4. Obtenemos $`y=\dfrac{C-\cos x}{x}`$.

</details>

## Problema 4.6

Halle la solución general de $`y'-2xy=x`$.

**Respuesta:** $`y=Ce^{x^{2}}-\tfrac12`$

<details>
<summary><b>Solución</b></summary>

1. Escribimos la ecuación en la forma $`y'=p(x)y+q(x)`$: $`p=2x,\ q=x`$.
2. Sustitución $`y=u\,v`$ con $`v'=pv`$: $`v=e^{x^{2}}`$.
3. Entonces $`u'v=q`$: $`u=\int xe^{-x^{2}}dx=-\tfrac12e^{-x^{2}}+C`$.
4. Obtenemos $`y=Ce^{x^{2}}-\tfrac12`$.

</details>

## Problema 4.7

Halle la solución general de $`(1+x^{2})y'+2xy=\dfrac{1}{1+x^{2}}`$.

**Respuesta:** $`y=\dfrac{\arctan x+C}{1+x^{2}}`$

<details>
<summary><b>Solución</b></summary>

1. Escribimos la ecuación en la forma $`y'=p(x)y+q(x)`$: $`p=-\dfrac{2x}{1+x^{2}},\ q=\dfrac{1}{(1+x^{2})^{2}}`$.
2. Sustitución $`y=u\,v`$ con $`v'=pv`$: $`v=\dfrac{1}{1+x^{2}}`$.
3. Entonces $`u'v=q`$: $`u=\int\dfrac{dx}{1+x^{2}}=\arctan x+C`$.
4. Obtenemos $`y=\dfrac{\arctan x+C}{1+x^{2}}`$.

</details>

## Problema 4.8

Resuelva el problema de Cauchy $`y'+y=e^{-x}\cos x`$, $`y(0)=0`$.

**Respuesta:** $`y=e^{-x}\sin x`$

<details>
<summary><b>Solución</b></summary>

1. Escribimos la ecuación en la forma $`y'=p(x)y+q(x)`$: $`p=-1,\ q=e^{-x}\cos x`$.
2. Sustitución $`y=u\,v`$ con $`v'=pv`$: $`v=e^{-x}`$.
3. Entonces $`u'v=q`$: $`u=\int\cos x\,dx=\sin x+C`$.
4. De la condición inicial: $`C=0`$.
5. Obtenemos $`y=e^{-x}\sin x`$.

</details>
