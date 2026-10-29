---
id: vector-norms
type: property
aliases: [norma euclídea, norma del máximo, equivalencia de normas]
tags: [ode/normal-systems]
sources: ["[[Lec06.pdf#page=10]]", "[[Lec06-es#^s10]]", "[[Lec06.pdf#page=11]]", "[[Lec06-es#^s11]]"]
prereqs: []
used_in: ["[[Norma matricial]]", "[[Condición de Lipschitz]]"]
status: verified
---
# Normas vectoriales

> [!definition] Normas de un vector (diapositiva)
> $x=\begin{pmatrix}x_1\\ \vdots\\ x_m\end{pmatrix}\in\mathbb{R}^m$;
> $$
> \|x\|=\sqrt{x_1^2+x_2^2+\dots+x_m^2}\ \text{— norma euclídea del vector;}\qquad |x|=\max_{1\leqslant i\leqslant m}|x_i|.
> $$
> ([[Lec06.pdf#page=10|L6, diap. 10]])

^def

> [!theorem] Desigualdad entre las normas
> $$
> \frac{1}{\sqrt m}\|x\|\leqslant|x|\leqslant\|x\|
> $$
> ([[Lec06.pdf#page=10|L6, diap. 10]])

^thm

> [!proof]- Demostración (pizarra; en la pizarra la dimensión se denota $n$)
> $$
> |x|^2=\max_{1\le i\le n}|x_i|^2\le x_1^2+x_2^2+\dots+x_n^2\ \Rightarrow\ |x|\le\|x\|.
> $$
> Por otro lado,
> $$
> \underbrace{x_1^2+x_2^2+\dots+x_n^2}_{\|x\|^2}\le n\cdot\underbrace{\max_{1\le i\le n}|x_i|^2}_{|x|^2}\ \Rightarrow\ \|x\|\le\sqrt n\,|x|.
> $$
> Así, $|x|\le\|x\|$ y $\|x\|\le\sqrt n\,|x|$ $\Rightarrow$ $\dfrac{1}{\sqrt n}\|x\|\le|x|\le\|x\|$. ∎ ([[Lec06.pdf#page=11|L6, diap. 11]])

^proof
