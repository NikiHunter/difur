---
id: practice-13
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/linear-homogeneous
added_by: claude
---
# Práctica 13 — Wronskiano e independencia lineal

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 13 — Wronskiano e independencia lineal.md`](<../../../diffeq/es/Práctica/Práctica 13 — Wronskiano e independencia lineal.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [Wronskiano](../Conceptos/Wronskiano.md), [Sistema fundamental de soluciones](<../Conceptos/Sistema fundamental de soluciones.md>).

## Problema 13.1

Calcule el wronskiano de $`e^{x},\ e^{2x}`$. ¿Son las funciones linealmente independientes?

**Respuesta:** $`W=e^{3x}\neq0`$: independientes.

<details>
<summary><b>Solución</b></summary>

1. El wronskiano: $`W=\begin{vmatrix}e^{x}&e^{2x}\\e^{x}&2e^{2x}\end{vmatrix}=e^{3x}`$.
2. Como $`W\neq0`$, las funciones son linealmente independientes.

</details>

## Problema 13.2

Calcule el wronskiano de $`1,\ x,\ x^{2}`$. ¿Son las funciones linealmente independientes?

**Respuesta:** $`W=2`$: independientes.

<details>
<summary><b>Solución</b></summary>

1. El wronskiano: $`W=\begin{vmatrix}1&x&x^{2}\\0&1&2x\\0&0&2\end{vmatrix}=2`$.
2. Como $`W=2\neq0`$, las funciones son linealmente independientes.

</details>

## Problema 13.3

Calcule el wronskiano de $`\sin x,\ \cos x`$. ¿Son las funciones linealmente independientes?

**Respuesta:** $`W=-1`$: independientes.

<details>
<summary><b>Solución</b></summary>

1. El wronskiano: $`W=\begin{vmatrix}\sin x&\cos x\\\cos x&-\sin x\end{vmatrix}=-1`$.
2. Como $`W\neq0`$, las funciones son linealmente independientes.

</details>

## Problema 13.4

Calcule el wronskiano de $`x,\ |x|`$. ¿Son las funciones linealmente independientes?

**Respuesta:** $`W\equiv0`$ para $`x\neq0`$, pero las funciones son independientes en $`\mathbb R`$.

<details>
<summary><b>Solución</b></summary>

1. El wronskiano: $`W=x\,\mathrm{sgn}\,x-|x|=0\ \ (x\neq0)`$.
2. Pero las funciones son independientes en $`\mathbb R`$: $`c_1x+c_2|x|\equiv0\Rightarrow c_1=c_2=0`$ (sustituya $`x=\pm1`$).
3. No hay contradicción con el teorema 3.2.2: $`x,\ |x|`$ no son soluciones de una misma EDLH-2 en $`\mathbb R`$.

</details>

## Problema 13.5

Calcule el wronskiano de $`e^{x},\ xe^{x}`$. ¿Son las funciones linealmente independientes?

**Respuesta:** $`W=e^{2x}\neq0`$: independientes.

<details>
<summary><b>Solución</b></summary>

1. El wronskiano: $`W=\begin{vmatrix}e^{x}&xe^{x}\\e^{x}&(x+1)e^{x}\end{vmatrix}=e^{2x}`$.
2. Como $`W\neq0`$, las funciones son linealmente independientes.

</details>
