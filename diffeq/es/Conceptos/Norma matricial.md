---
id: matrix-norm
type: property
aliases: [norma de una matriz, estimación de un producto de matrices]
tags: [ode/normal-systems]
sources: ["[[Lec06.pdf#page=12]]", "[[Lec06-es#^s12]]"]
prereqs: ["[[Normas vectoriales]]"]
used_in: ["[[Criterio de lipschitzianidad local]]"]
status: verified
---
# Norma matricial

> [!definition] Norma matricial (diapositiva)
> $$
> \mathbb{A}=\begin{pmatrix}a_{11}&\dots&a_{1n}\\ \vdots&&\vdots\\ a_{m1}&\dots&a_{mn}\end{pmatrix}_{m\times n},\quad
> \mathbb{B}=\begin{pmatrix}b_{11}&\dots&b_{1k}\\ \vdots&&\vdots\\ b_{n1}&\dots&b_{nk}\end{pmatrix}_{n\times k},\quad
> \mathbb{C}=\mathbb{A}\cdot\mathbb{B}=\begin{pmatrix}c_{11}&\dots&c_{1k}\\ \vdots&&\vdots\\ c_{m1}&\dots&c_{mk}\end{pmatrix}_{m\times k}
> $$
> (los tamaños están añadidos a mano);
> $$
> \|\mathbb{A}\|=\max_{i,j}|a_{ij}|,\qquad c_{ij}=\sum_{p=1}^{n}a_{ip}\cdot b_{pj}.
> $$
> ([[Lec06.pdf#page=12|L6, diap. 12]])

^def

> [!theorem] Estimación de los elementos de un producto (diapositiva)
> $$
> |c_{ij}|=\Bigl|\sum_{p=1}^{n}a_{ip}\cdot b_{pj}\Bigr|\leqslant\sum_{p=1}^{n}|a_{ip}||b_{pj}|\leqslant\sum_{p=1}^{n}\|\mathbb{A}\|\|\mathbb{B}\|=n\|\mathbb{A}\|\|\mathbb{B}\|
> $$
> ([[Lec06.pdf#page=12|L6, diap. 12]])

^thm
