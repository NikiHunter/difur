---
id: practice-11
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/extension
added_by: claude
---
# Práctica 11 — Prolongación y soluciones completas

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 11 — Prolongación y soluciones completas.md`](<../../../diffeq/es/Práctica/Práctica 11 — Prolongación y soluciones completas.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [Prolongación de una solución](<../Conceptos/Prolongación de una solución.md>), [Solución completa](<../Conceptos/Solución completa.md>), [Teorema de la solución completa y un compacto](<../Conceptos/Teorema de la solución completa y un compacto.md>).

## Problema 11.1

Halle la solución completa del problema de Cauchy $`y'=y^{2}`$, $`y(0)=1`$ y su intervalo de existencia.

**Respuesta:** $`y=\dfrac{1}{1-x}`$, $`-\infty<x<1`$

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`\dfrac{dy}{y^{2}}=dx`$.
2. Integramos: $`-\dfrac1y=x-1`$.
3. Despejamos $`y`$: $`y=\dfrac{1}{1-x}`$.
4. La solución explota: $`\lim_{x\to1-0}y(x)=+\infty`$; abandona todo compacto (teorema 2.6.3).

</details>

## Problema 11.2

Halle la solución completa del problema de Cauchy $`y'=1+y^{2}`$, $`y(0)=0`$ y su intervalo de existencia.

**Respuesta:** $`y=\tan x`$, $`-\dfrac{\pi}{2}<x<\dfrac{\pi}{2}`$

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`\dfrac{dy}{1+y^{2}}=dx`$.
2. Integramos: $`\arctan y=x`$.
3. Despejamos $`y`$: $`y=\tan x`$.
4. La solución explota: $`\lim_{x\to\pm\pi/2}|y(x)|=+\infty`$; abandona todo compacto (teorema 2.6.3).

</details>

## Problema 11.3

Halle la solución completa del problema de Cauchy $`y'=-y^{2}`$, $`y(0)=1`$ y su intervalo de existencia.

**Respuesta:** $`y=\dfrac{1}{1+x}`$, $`-1<x<+\infty`$

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`-\dfrac{dy}{y^{2}}=dx`$.
2. Integramos: $`\dfrac1y=x+1`$.
3. Despejamos $`y`$: $`y=\dfrac{1}{1+x}`$.
4. La solución explota: $`\lim_{x\to-1+0}y(x)=+\infty`$; abandona todo compacto (teorema 2.6.3).

</details>

## Problema 11.4

Halle la solución completa del problema de Cauchy $`y'=2xy^{2}`$, $`y(0)=1`$ y su intervalo de existencia.

**Respuesta:** $`y=\dfrac{1}{1-x^{2}}`$, $`-1<x<1`$

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`\dfrac{dy}{y^{2}}=2x\,dx`$.
2. Integramos: $`-\dfrac1y=x^{2}-1`$.
3. Despejamos $`y`$: $`y=\dfrac{1}{1-x^{2}}`$.
4. La solución explota: $`\lim_{x\to\pm1}y(x)=+\infty`$; abandona todo compacto (teorema 2.6.3).

</details>

## Problema 11.5

Halle la solución completa del problema de Cauchy $`y'=e^{y}`$, $`y(0)=0`$ y su intervalo de existencia.

**Respuesta:** $`y=-\ln(1-x)`$, $`-\infty<x<1`$

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`e^{-y}\,dy=dx`$.
2. Integramos: $`-e^{-y}=x-1`$.
3. Despejamos $`y`$: $`y=-\ln(1-x)`$.
4. La solución explota: $`\lim_{x\to1-0}y(x)=+\infty`$; abandona todo compacto (teorema 2.6.3).

</details>
