---
id: matrix-norm
type: property
status: verified
tags:
- ode/normal-systems
---
# Norma matricial

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Norma matricial.md`](<../../../diffeq/es/Conceptos/Norma matricial.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Norma matricial (diapositiva)**
>
> ```math
> \mathbb{A}=\begin{pmatrix}a_{11}&\dots&a_{1n}\\ \vdots&&\vdots\\ a_{m1}&\dots&a_{mn}\end{pmatrix}_{m\times n},\quad
> \mathbb{B}=\begin{pmatrix}b_{11}&\dots&b_{1k}\\ \vdots&&\vdots\\ b_{n1}&\dots&b_{nk}\end{pmatrix}_{n\times k},\quad
> \mathbb{C}=\mathbb{A}\cdot\mathbb{B}=\begin{pmatrix}c_{11}&\dots&c_{1k}\\ \vdots&&\vdots\\ c_{m1}&\dots&c_{mk}\end{pmatrix}_{m\times k}
> ```
> (los tamaños están añadidos a mano);
> ```math
> \|\mathbb{A}\|=\max_{i,j}|a_{ij}|,\qquad c_{ij}=\sum_{p=1}^{n}a_{ip}\cdot b_{pj}.
> ```
> ([L6, diap. 12](../Fuentes/Texto/Lec06-es.md#s12))

<a id="thm"></a>

> **Estimación de los elementos de un producto (diapositiva)**
>
> ```math
> |c_{ij}|=\Bigl|\sum_{p=1}^{n}a_{ip}\cdot b_{pj}\Bigr|\leqslant\sum_{p=1}^{n}|a_{ip}||b_{pj}|\leqslant\sum_{p=1}^{n}\|\mathbb{A}\|\|\mathbb{B}\|=n\|\mathbb{A}\|\|\mathbb{B}\|
> ```
> ([L6, diap. 12](../Fuentes/Texto/Lec06-es.md#s12))
