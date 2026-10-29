---
id: wronskian
type: definition
status: verified
tags:
- ode/linear-homogeneous
---
# Wronskiano

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Wronskiano.md`](../../../diffeq/es/Conceptos/Wronskiano.md). Edite la fuente, no este archivo.

Consideremos $`n`$ soluciones de la EDLH-$`n`$ $`x_1(t),\dots,x_n(t)`$. ([L12, diap. 7](../Fuentes/Texto/Lec12-es.md#s7))

<a id="def"></a>

> **Definición 3.2.1**
>
> La función escalar
> ```math
> \mathcal{W}(t):=\begin{vmatrix}x_1(t)&\dots&x_n(t)\\ x_1'(t)&\dots&x_n'(t)\\ \vdots&\vdots&\vdots\\ x_1^{(n-1)}(t)&\dots&x_n^{(n-1)}(t)\end{vmatrix}
> ```
> se llama **determinante de Wronski** o **wronskiano** de nuestro sistema de ecuaciones. ([L12, diap. 7](../Fuentes/Texto/Lec12-es.md#s7))

Para $`n=2`$ (se usa en el ejemplo del método de Lagrange): $`\mathcal W=\begin{vmatrix}x_1&x_2\\ x_1'&x_2'\end{vmatrix}=x_1x_2'-x_2x_1'`$ — la definición 3.2.1 desarrollada. ([L12, diap. 7](../Fuentes/Texto/Lec12-es.md#s7))
