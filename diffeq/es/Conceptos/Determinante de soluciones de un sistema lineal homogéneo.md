---
id: system-wronskian
type: definition
aliases: [definición 4.2.2, "W(t) = det(x1(t), ..., xn(t))", wronskiano de un sistema]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=11]]", "[[Lec15-es#^s11]]", "[[Lec15.pdf#page=12]]", "[[Lec15-es#^s12]]"]
prereqs: ["[[Sistema lineal homogéneo]]", "[[Wronskiano]]"]
used_in: ["[[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]]", "[[Fórmula de Ostrogradski–Liouville]]"]
status: verified
---
# Determinante de soluciones de un sistema lineal homogéneo

> [!definition] Definición 4.2.2
> Sean $x_1(t),\dots,x_n(t)$ soluciones de un sistema lineal homogéneo en $\mathbb{R}^n$.
> $$
> W(t):=\det(x_1(t),\dots,x_n(t)).
> $$
> ([[Lec15.pdf#page=11|L15, diap. 11]])

^def

> [!warning] Observación en la pizarra: «¡¡¡No confundir!!!»
> - Para la ecuación $x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=0$ — el **wronskiano** $\mathcal W(t)=\begin{vmatrix}x_1(t)&\dots&x_n(t)\\ x_1'(t)&\dots&x_n'(t)\\ \dots&\dots&\dots\\ x_1^{(n-1)}(t)&\dots&x_n^{(n-1)}(t)\end{vmatrix}$.
> - Para el sistema $\dfrac{dx}{dt}=\mathbb{P}(t)x$, $x=x(t)\in\mathbb{R}^n$: $W(t)=|x_1(t)\ x_2(t)\ \dots\ x_n(t)|$ — el determinante formado por las columnas solución $x_i(t)=(x_{i1}(t),\dots,x_{in}(t))^T$.
>
> ([[Lec15.pdf#page=12|L15, diap. 12]])
