---
id: practice-06
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Práctica 06 — Ecuaciones exactas

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 06 — Ecuaciones exactas.md`](<../../../diffeq/es/Práctica/Práctica 06 — Ecuaciones exactas.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [Ecuación exacta](<../Conceptos/Ecuación exacta.md>), [Criterio de ecuación exacta](<../Conceptos/Criterio de ecuación exacta.md>), [Resolución de la ecuación exacta](<../Conceptos/Resolución de la ecuación exacta.md>).

## Problema 6.1

Halle la integral general de $`(2x+y)\,dx+(x+2y)\,dy=0`$.

**Respuesta:** $`x^{2}+xy+y^{2}=C`$

<details>
<summary><b>Solución</b></summary>

1. Comprobamos el criterio: $`\dfrac{\partial m}{\partial y}=1=\dfrac{\partial n}{\partial x}`$, luego la ecuación es exacta.
2. Buscamos $`u`$ con $`u_x=m`$, $`u_y=n`$: $`u=x^{2}+xy+y^{2}`$.
3. La integral general: $`x^{2}+xy+y^{2}=C`$.

</details>

## Problema 6.2

Halle la integral general de $`(3x^{2}+6xy^{2})\,dx+(6x^{2}y+4y^{3})\,dy=0`$.

**Respuesta:** $`x^{3}+3x^{2}y^{2}+y^{4}=C`$

<details>
<summary><b>Solución</b></summary>

1. Comprobamos el criterio: $`m_y=12xy=n_x`$, luego la ecuación es exacta.
2. Buscamos $`u`$ con $`u_x=m`$, $`u_y=n`$: $`u=x^{3}+3x^{2}y^{2}+y^{4}`$.
3. La integral general: $`x^{3}+3x^{2}y^{2}+y^{4}=C`$.

</details>

## Problema 6.3

Halle la integral general de $`(e^{x}\sin y+2x)\,dx+(e^{x}\cos y-1)\,dy=0`$.

**Respuesta:** $`e^{x}\sin y+x^{2}-y=C`$

<details>
<summary><b>Solución</b></summary>

1. Comprobamos el criterio: $`m_y=e^{x}\cos y=n_x`$, luego la ecuación es exacta.
2. Buscamos $`u`$ con $`u_x=m`$, $`u_y=n`$: $`u=e^{x}\sin y+x^{2}-y`$.
3. La integral general: $`e^{x}\sin y+x^{2}-y=C`$.

</details>

## Problema 6.4

Halle la integral general de $`(y\cos x+2xe^{y})\,dx+(\sin x+x^{2}e^{y}-1)\,dy=0`$.

**Respuesta:** $`y\sin x+x^{2}e^{y}-y=C`$

<details>
<summary><b>Solución</b></summary>

1. Comprobamos el criterio: $`m_y=\cos x+2xe^{y}=n_x`$, luego la ecuación es exacta.
2. Buscamos $`u`$ con $`u_x=m`$, $`u_y=n`$: $`u=y\sin x+x^{2}e^{y}-y`$.
3. La integral general: $`y\sin x+x^{2}e^{y}-y=C`$.

</details>

## Problema 6.5

Halle la curva integral de $`(2xy-\sin x)\,dx+(x^{2}-2y)\,dy=0`$ con $`y(0)=1`$.

**Respuesta:** $`x^{2}y+\cos x-y^{2}=0`$

<details>
<summary><b>Solución</b></summary>

1. Comprobamos el criterio: $`m_y=2x=n_x`$, luego la ecuación es exacta.
2. Buscamos $`u`$ con $`u_x=m`$, $`u_y=n`$: $`u=x^{2}y+\cos x-y^{2}`$.
3. De la condición inicial: $`u(0,1)=0+1-1=0`$.
4. La integral general: $`x^{2}y+\cos x-y^{2}=0`$.

</details>

## Problema 6.6

Halle la integral general de $`(\ln y+2x)\,dx+\Bigl(\dfrac{x}{y}-1\Bigr)dy=0\ \ (y>0)`$.

**Respuesta:** $`x\ln y+x^{2}-y=C`$

<details>
<summary><b>Solución</b></summary>

1. Comprobamos el criterio: $`m_y=\dfrac1y=n_x`$, luego la ecuación es exacta.
2. Buscamos $`u`$ con $`u_x=m`$, $`u_y=n`$: $`u=x\ln y+x^{2}-y`$.
3. La integral general: $`x\ln y+x^{2}-y=C`$.

</details>
