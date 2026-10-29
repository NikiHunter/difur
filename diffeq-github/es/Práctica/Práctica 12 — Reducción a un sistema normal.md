---
id: practice-12
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/normal-systems
added_by: claude
---
# Práctica 12 — Reducción a un sistema normal

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 12 — Reducción a un sistema normal.md`](<../../../diffeq/es/Práctica/Práctica 12 — Reducción a un sistema normal.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [Reducción de una EDO de orden m a un sistema normal](<../Conceptos/Reducción de una EDO de orden m a un sistema normal.md>), [Sistema normal](<../Conceptos/Sistema normal.md>).

## Problema 12.1

Reduzca $`y'''-xy'+y^{2}=0`$ a un sistema normal.

**Respuesta:** $`\begin{cases}y_1'=y_2\\ y_2'=y_3\\ y_3'=xy_2-y_1^{2}\end{cases}`$

<details>
<summary><b>Solución</b></summary>

1. Introducimos $`y_1=y,\ y_2=y',\ y_3=y''`$.
2. Obtenemos el sistema normal $`\begin{cases}y_1'=y_2\\ y_2'=y_3\\ y_3'=xy_2-y_1^{2}\end{cases}`$.

</details>

## Problema 12.2

Reduzca $`y''+\sin y=0`$ a un sistema normal.

**Respuesta:** $`\begin{cases}y_1'=y_2\\ y_2'=-\sin y_1\end{cases}`$

<details>
<summary><b>Solución</b></summary>

1. Introducimos $`y_1=y,\ y_2=y'`$.
2. Obtenemos el sistema normal $`\begin{cases}y_1'=y_2\\ y_2'=-\sin y_1\end{cases}`$.

</details>

## Problema 12.3

Reduzca $`y''+p(x)y'+q(x)y=f(x)`$ a un sistema normal.

**Respuesta:** $`Y'=\begin{pmatrix}0&1\\-q&-p\end{pmatrix}Y+\begin{pmatrix}0\\f\end{pmatrix}`$, $`Y=\begin{pmatrix}y\\y'\end{pmatrix}`$

<details>
<summary><b>Solución</b></summary>

1. Introducimos $`y_1=y,\ y_2=y'`$.
2. Obtenemos el sistema normal $`\begin{cases}y_1'=y_2\\ y_2'=-q(x)y_1-p(x)y_2+f(x)\end{cases}`$.

</details>
