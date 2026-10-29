---
id: jacobian-matrix
type: definition
aliases: [jacobiano, "∂f/∂x"]
tags: [ode/lipschitz]
sources: ["[[Lec07.pdf#page=6]]", "[[Lec07-es#^s6]]"]
prereqs: []
used_in: ["[[Criterio de lipschitzianidad local]]"]
status: verified
---
# Matriz jacobiana

> [!definition] Recordatorio (pizarra)
> $f:G\subset\mathbb{R}^{m+1}_{t,x}\mapsto\mathbb{R}^m$, $f=\begin{pmatrix}f_1\\ \vdots\\ f_m\end{pmatrix}$;
> $$
> \frac{\partial f_1}{\partial x_1}=\lim_{h\to0}\frac{f_1(t,x_1+h,x_2,\dots,x_m)-f_1(t,x_1,x_2,\dots,x_m)}{h},\qquad
> \frac{\partial f}{\partial x_1}=\begin{pmatrix}\dfrac{\partial f_1}{\partial x_1}\\ \vdots\\ \dfrac{\partial f_m}{\partial x_1}\end{pmatrix};
> $$
> $$
> \frac{\partial f}{\partial x}=\begin{pmatrix}\dfrac{\partial f_1}{\partial x_1}&\dots&\dfrac{\partial f_1}{\partial x_m}\\ \dots&\dots&\dots\\ \dfrac{\partial f_m}{\partial x_1}&\dots&\dfrac{\partial f_m}{\partial x_m}\end{pmatrix}\ \text{— matriz jacobiana (jacobiano).}
> $$
> $\dfrac{\partial f}{\partial x}\in C(G)$ si $\forall$ elemento de la matriz $\dfrac{\partial f}{\partial x}$ es continuo. ([[Lec07.pdf#page=6|L7, diap. 6]])

^def

> [!warning] ⟦U-L07P06⟧ Orientación de la página
> En la parte 1 la página figura como invertida. En la revisión de la etapa 2 se mostró en orientación normal; lo anterior está cotejado con la imagen. ([[Lec07.pdf#page=6|L7, diap. 6]])
