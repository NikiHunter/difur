---
id: practice-20
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/linear-systems
added_by: claude
---
# Práctica 20 — Matriz fundamental

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 20 — Matriz fundamental.md`](<../../../diffeq/es/Práctica/Práctica 20 — Matriz fundamental.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [Matriz fundamental](<../Conceptos/Matriz fundamental.md>), [Teorema de la forma general de una matriz fundamental](<../Conceptos/Teorema de la forma general de una matriz fundamental.md>).

## Problema 20.1

Compruebe que $`\Phi(t)=\begin{pmatrix}1&t\\0&1\end{pmatrix}`$ es una matriz fundamental del sistema $`\dot x=y`$, $`\dot y=0`$.

**Respuesta:** $`\Phi(t)=\begin{pmatrix}1&t\\0&1\end{pmatrix}`$

<details>
<summary><b>Solución</b></summary>

1. Comprobación: $`\Phi'=\begin{pmatrix}0&1\\0&0\end{pmatrix}=\mathbb{A}\Phi`$.
2. El determinante es $`\det\Phi=1\neq0`$, así que la matriz es fundamental.

</details>

## Problema 20.2

La matriz $`\Phi(t)=\begin{pmatrix}e^{t}&e^{2t}\\e^{t}&2e^{2t}\end{pmatrix}`$ es fundamental para cierto sistema $`\dot X=\mathbb{A}X`$ con $`\mathbb{A}`$ constante. Halle $`\mathbb{A}`$.

**Respuesta:** $`\mathbb{A}=\begin{pmatrix}0&1\\-2&3\end{pmatrix}`$, $`\dot x=y`$, $`\dot y=-2x+3y`$

<details>
<summary><b>Solución</b></summary>

1. El determinante es $`\det\Phi=e^{3t}\neq0`$, así que la matriz es fundamental.
2. Por el teorema 4.2.6 $`\Phi'=\mathbb A\Phi`$, de donde $`\mathbb{A}=\Phi'\Phi^{-1}=\begin{pmatrix}0&1\\-2&3\end{pmatrix}`$.

</details>

## Problema 20.3

Resuelva el problema de Cauchy para el sistema $`\begin{cases}\dot x=x+2y\\ \dot y=2x+y\end{cases}`$, $`x(0)=1,\ y(0)=3`$.

**Respuesta:** $`x=2e^{3t}-e^{-t}`$, $`y=2e^{3t}+e^{-t}`$

<details>
<summary><b>Solución</b></summary>

1. $`\Phi(t)=\begin{pmatrix}e^{3t}&e^{-t}\\e^{3t}&-e^{-t}\end{pmatrix},\ \Phi(0)^{-1}\begin{pmatrix}1\\3\end{pmatrix}=\begin{pmatrix}2\\-1\end{pmatrix}`$.
2. La solución del problema de Cauchy: $`X=\Phi(t)\Phi(0)^{-1}X_0=2e^{3t}\begin{pmatrix}1\\1\end{pmatrix}-e^{-t}\begin{pmatrix}1\\-1\end{pmatrix}`$.

</details>
