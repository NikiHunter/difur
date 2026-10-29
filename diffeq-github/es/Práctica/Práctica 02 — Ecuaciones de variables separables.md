---
id: practice-02
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Práctica 02 — Ecuaciones de variables separables

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 02 — Ecuaciones de variables separables.md`](<../../../diffeq/es/Práctica/Práctica 02 — Ecuaciones de variables separables.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [Ecuación de variables separables](<../Conceptos/Ecuación de variables separables.md>), [Separación de variables](<../Conceptos/Separación de variables.md>).

## Problema 2.1

Halle la solución general de $`y'=2xy`$.

**Respuesta:** $`y=Ce^{x^{2}}`$, $`C\in\mathbb{R}`$

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`\dfrac{dy}{y}=2x\,dx\quad(y\neq0)`$.
2. Integramos: $`\ln|y|=x^{2}+C_1`$.
3. Despejamos $`y`$: $`y=Ce^{x^{2}},\ C\neq0`$.
4. La solución $`y\equiv0`$, perdida al dividir, queda incluida en la respuesta con $`C=0`$.

</details>

## Problema 2.2

Resuelva el problema de Cauchy $`y'=y^{2}\cos x`$, $`y(0)=1`$.

**Respuesta:** $`y=\dfrac{1}{1-\sin x}`$, $`-\dfrac{3\pi}{2}<x<\dfrac{\pi}{2}`$

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`\dfrac{dy}{y^{2}}=\cos x\,dx`$.
2. Integramos: $`-\dfrac1y=\sin x+C`$.
3. De la condición inicial: $`-1=0+C,\ C=-1`$.
4. Despejamos $`y`$: $`y=\dfrac{1}{1-\sin x}`$.
5. La solución está definida para $`-\dfrac{3\pi}{2}<x<\dfrac{\pi}{2}`$ (el intervalo maximal que contiene el punto inicial).

</details>

## Problema 2.3

Halle la solución general de $`y'=\dfrac{y\ln y}{x}\ \ (x>0,\ y>0)`$.

**Respuesta:** $`y=e^{Cx}`$, $`C\in\mathbb{R}`$

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`\dfrac{dy}{y\ln y}=\dfrac{dx}{x}\quad(y\neq1)`$.
2. Integramos: $`\ln|\ln y|=\ln x+C_1`$.
3. Despejamos $`y`$: $`\ln y=Cx,\ y=e^{Cx},\ C\neq0`$.
4. La solución $`y\equiv1`$, perdida al dividir, queda incluida en la respuesta con $`C=0`$.

</details>

## Problema 2.4

Halle la solución general de $`(1+x^{2})\,dy-2xy\,dx=0`$.

**Respuesta:** $`y=C(1+x^{2})`$, $`C\in\mathbb{R}`$

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`\dfrac{dy}{y}=\dfrac{2x\,dx}{1+x^{2}}\quad(y\neq0)`$.
2. Integramos: $`\ln|y|=\ln(1+x^{2})+C_1`$.
3. Despejamos $`y`$: $`y=C(1+x^{2}),\ C\neq0`$.
4. La solución $`y\equiv0`$, perdida al dividir, queda incluida en la respuesta con $`C=0`$.

</details>

## Problema 2.5

Resuelva el problema de Cauchy $`y'=e^{x-y}`$, $`y(0)=0`$.

**Respuesta:** $`y=x`$

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`e^{y}\,dy=e^{x}\,dx`$.
2. Integramos: $`e^{y}=e^{x}+C`$.
3. De la condición inicial: $`1=1+C,\ C=0`$.
4. Despejamos $`y`$: $`y=x`$.

</details>

## Problema 2.6

Resuelva el problema de Cauchy $`y'=\dfrac{1+y^{2}}{1+x^{2}}`$, $`y(0)=1`$.

**Respuesta:** $`y=\dfrac{1+x}{1-x}`$, $`x<1`$

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`\dfrac{dy}{1+y^{2}}=\dfrac{dx}{1+x^{2}}`$.
2. Integramos: $`\arctan y=\arctan x+C`$.
3. De la condición inicial: $`C=\dfrac{\pi}{4}`$.
4. Despejamos $`y`$: $`y=\tan\Bigl(\arctan x+\dfrac{\pi}{4}\Bigr)=\dfrac{1+x}{1-x}`$.
5. La solución está definida para $`x<1`$ (el intervalo maximal que contiene el punto inicial).

</details>

## Problema 2.7

Halle la integral general de $`xyy'=1-x^{2}`$.

**Respuesta:** $`x^{2}+y^{2}-2\ln|x|=C`$

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`y\,dy=\Bigl(\dfrac1x-x\Bigr)dx`$.
2. Integramos: $`\dfrac{y^{2}}{2}=\ln|x|-\dfrac{x^{2}}{2}+C_1`$.
3. Obtenemos $`x^{2}+y^{2}-2\ln|x|=C`$.

</details>

## Problema 2.8

Resuelva el problema de Cauchy $`y'=y(1-y)`$, $`y(0)=\tfrac12`$.

**Respuesta:** $`y=\dfrac{1}{1+e^{-x}}`$

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`\dfrac{dy}{y(1-y)}=dx\quad(y\neq0,1)`$.
2. Integramos: $`\ln\Bigl|\dfrac{y}{1-y}\Bigr|=x+C_1`$.
3. De la condición inicial: $`\dfrac{y}{1-y}=e^{x}`$.
4. Despejamos $`y`$: $`y=\dfrac{1}{1+e^{-x}}`$.
5. Al dividir pueden perderse soluciones; la comprobación muestra que $`y\equiv0,\ y\equiv1`$ también es solución.

</details>
