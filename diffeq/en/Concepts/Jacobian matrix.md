---
id: jacobian-matrix
type: definition
aliases: [Jacobian, "∂f/∂x"]
tags: [ode/lipschitz]
sources: ["[[Lec07.pdf#page=6]]", "[[Lec07-en#^s6]]"]
prereqs: []
used_in: ["[[Criterion of local Lipschitz continuity]]"]
status: verified
---
# Jacobian matrix

> [!definition] Refresher (board)
> $f:G\subset\mathbb{R}^{m+1}_{t,x}\mapsto\mathbb{R}^m$, $f=\begin{pmatrix}f_1\\ \vdots\\ f_m\end{pmatrix}$;
> $$
> \frac{\partial f_1}{\partial x_1}=\lim_{h\to0}\frac{f_1(t,x_1+h,x_2,\dots,x_m)-f_1(t,x_1,x_2,\dots,x_m)}{h},\qquad
> \frac{\partial f}{\partial x_1}=\begin{pmatrix}\dfrac{\partial f_1}{\partial x_1}\\ \vdots\\ \dfrac{\partial f_m}{\partial x_1}\end{pmatrix};
> $$
> $$
> \frac{\partial f}{\partial x}=\begin{pmatrix}\dfrac{\partial f_1}{\partial x_1}&\dots&\dfrac{\partial f_1}{\partial x_m}\\ \dots&\dots&\dots\\ \dfrac{\partial f_m}{\partial x_1}&\dots&\dfrac{\partial f_m}{\partial x_m}\end{pmatrix}\ \text{— the Jacobian matrix (Jacobian).}
> $$
> $\dfrac{\partial f}{\partial x}\in C(G)$ if $\forall$ entry of the matrix $\dfrac{\partial f}{\partial x}$ is continuous. ([[Lec07.pdf#page=6|L7, sl. 6]])

^def

> [!warning] ⟦U-L07P06⟧ Page orientation
> In part 1 the page is marked as upside down. In the stage 2 check it rendered in normal orientation; the text above is checked against the image. ([[Lec07.pdf#page=6|L7, sl. 6]])
