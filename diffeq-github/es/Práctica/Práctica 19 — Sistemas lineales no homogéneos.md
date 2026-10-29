---
id: practice-19
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/linear-systems
added_by: claude
---
# Práctica 19 — Sistemas lineales no homogéneos

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 19 — Sistemas lineales no homogéneos.md`](<../../../diffeq/es/Práctica/Práctica 19 — Sistemas lineales no homogéneos.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [Sistema lineal no homogéneo](<../Conceptos/Sistema lineal no homogéneo.md>), [Método de Lagrange para sistemas lineales](<../Conceptos/Método de Lagrange para sistemas lineales.md>).

## Problema 19.1

Resuelva el sistema $`\begin{cases}\dot x=y+1\\ \dot y=-x\end{cases}`$.

**Respuesta:** $`X=C_1\begin{pmatrix}\cos t\\-\sin t\end{pmatrix}+C_2\begin{pmatrix}\sin t\\\cos t\end{pmatrix}+\begin{pmatrix}0\\-1\end{pmatrix}`$

<details>
<summary><b>Solución</b></summary>

1. Buscamos una solución particular constante a partir de $`\mathbb A X+f=0`$: $`X_p=(0,-1)^{T}`$.
2. La solución general: $`X=C_1\begin{pmatrix}\cos t\\-\sin t\end{pmatrix}+C_2\begin{pmatrix}\sin t\\\cos t\end{pmatrix}+\begin{pmatrix}0\\-1\end{pmatrix}`$.

</details>

## Problema 19.2

Resuelva el sistema $`\begin{cases}\dot x=x+y\\ \dot y=y+e^{t}\end{cases}`$.

**Respuesta:** $`X=e^{t}\Bigl[\begin{pmatrix}C_1+C_2t\\C_2\end{pmatrix}+\begin{pmatrix}\tfrac{t^{2}}{2}\\t\end{pmatrix}\Bigr]`$

<details>
<summary><b>Solución</b></summary>

1. Método de Lagrange: $`\Phi=e^{t}\begin{pmatrix}1&t\\0&1\end{pmatrix},\ \Phi^{-1}f=\begin{pmatrix}-t\\1\end{pmatrix},\ \varphi=\Phi\int\Phi^{-1}f\,dt=e^{t}\begin{pmatrix}\tfrac{t^{2}}{2}\\t\end{pmatrix}`$.
2. La solución general: $`X=e^{t}\Bigl[\begin{pmatrix}C_1+C_2t\\C_2\end{pmatrix}+\begin{pmatrix}\tfrac{t^{2}}{2}\\t\end{pmatrix}\Bigr]`$.

</details>

## Problema 19.3

Resuelva el sistema $`\begin{cases}\dot x=y\\ \dot y=-x+2\cos t\end{cases}`$.

**Respuesta:** $`X=C_1\begin{pmatrix}\cos t\\-\sin t\end{pmatrix}+C_2\begin{pmatrix}\sin t\\\cos t\end{pmatrix}+\begin{pmatrix}t\sin t\\\sin t+t\cos t\end{pmatrix}`$

<details>
<summary><b>Solución</b></summary>

1. Método de Lagrange: $`\varphi=\Phi\int\Phi^{-1}f\,dt,\ \Phi=\begin{pmatrix}\cos t&\sin t\\-\sin t&\cos t\end{pmatrix}`$.
2. Una solución particular: $`X_p=(t\sin t,\ \sin t+t\cos t)^{T}`$.
3. La solución general: $`X=C_1\begin{pmatrix}\cos t\\-\sin t\end{pmatrix}+C_2\begin{pmatrix}\sin t\\\cos t\end{pmatrix}+\begin{pmatrix}t\sin t\\\sin t+t\cos t\end{pmatrix}`$.

</details>

## Problema 19.4

Resuelva el sistema $`\begin{cases}\dot x=x+2y+2\\ \dot y=2x+y-1\end{cases}`$.

**Respuesta:** $`X=C_1e^{3t}\begin{pmatrix}1\\1\end{pmatrix}+C_2e^{-t}\begin{pmatrix}1\\-1\end{pmatrix}+\begin{pmatrix}\tfrac43\\-\tfrac53\end{pmatrix}`$

<details>
<summary><b>Solución</b></summary>

1. Buscamos una solución particular constante a partir de $`\mathbb A X+f=0`$: $`X_p=\Bigl(\tfrac43,-\tfrac53\Bigr)^{T}`$.
2. La solución general: $`X=C_1e^{3t}\begin{pmatrix}1\\1\end{pmatrix}+C_2e^{-t}\begin{pmatrix}1\\-1\end{pmatrix}+\begin{pmatrix}\tfrac43\\-\tfrac53\end{pmatrix}`$.

</details>
