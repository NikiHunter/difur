---
id: matrix-norm
type: property
aliases: [norm of a matrix, estimate of a matrix product]
tags: [ode/normal-systems]
sources: ["[[Lec06.pdf#page=12]]", "[[Lec06-en#^s12]]"]
prereqs: ["[[Vector norms]]"]
used_in: ["[[Criterion of local Lipschitz continuity]]"]
status: verified
---
# Matrix norm

> [!definition] Matrix norm (slide)
> $$
> \mathbb{A}=\begin{pmatrix}a_{11}&\dots&a_{1n}\\ \vdots&&\vdots\\ a_{m1}&\dots&a_{mn}\end{pmatrix}_{m\times n},\quad
> \mathbb{B}=\begin{pmatrix}b_{11}&\dots&b_{1k}\\ \vdots&&\vdots\\ b_{n1}&\dots&b_{nk}\end{pmatrix}_{n\times k},\quad
> \mathbb{C}=\mathbb{A}\cdot\mathbb{B}=\begin{pmatrix}c_{11}&\dots&c_{1k}\\ \vdots&&\vdots\\ c_{m1}&\dots&c_{mk}\end{pmatrix}_{m\times k}
> $$
> (the sizes are added by hand);
> $$
> \|\mathbb{A}\|=\max_{i,j}|a_{ij}|,\qquad c_{ij}=\sum_{p=1}^{n}a_{ip}\cdot b_{pj}.
> $$
> ([[Lec06.pdf#page=12|L6, sl. 12]])

^def

> [!theorem] Estimate of the entries of a product (slide)
> $$
> |c_{ij}|=\Bigl|\sum_{p=1}^{n}a_{ip}\cdot b_{pj}\Bigr|\leqslant\sum_{p=1}^{n}|a_{ip}||b_{pj}|\leqslant\sum_{p=1}^{n}\|\mathbb{A}\|\|\mathbb{B}\|=n\|\mathbb{A}\|\|\mathbb{B}\|
> $$
> ([[Lec06.pdf#page=12|L6, sl. 12]])

^thm
