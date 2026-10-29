---
id: wronskian
type: definition
aliases: [determinante de Wronski, definición 3.2.1, "W(t)"]
tags: [ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=7]]", "[[Lec12-es#^s7]]"]
prereqs: ["[[Ecuación lineal homogénea de orden n]]"]
used_in: ["[[Método de Lagrange]]", "[[Sistema fundamental real de soluciones]]", "[[Determinante de soluciones de un sistema lineal homogéneo]]", "[[Ejemplo — método de Lagrange para n = 2]]", "[[Teorema de las propiedades del wronskiano]]", "[[Fórmula de Ostrogradski–Liouville]]"]
status: verified
---
# Wronskiano

Consideremos $n$ soluciones de la EDLH-$n$ $x_1(t),\dots,x_n(t)$. ([[Lec12.pdf#page=7|L12, diap. 7]])

> [!definition] Definición 3.2.1
> La función escalar
> $$
> \mathcal{W}(t):=\begin{vmatrix}x_1(t)&\dots&x_n(t)\\ x_1'(t)&\dots&x_n'(t)\\ \vdots&\vdots&\vdots\\ x_1^{(n-1)}(t)&\dots&x_n^{(n-1)}(t)\end{vmatrix}
> $$
> se llama **determinante de Wronski** o **wronskiano** de nuestro sistema de ecuaciones. ([[Lec12.pdf#page=7|L12, diap. 7]])

^def

Para $n=2$ (se usa en el ejemplo del método de Lagrange): $\mathcal W=\begin{vmatrix}x_1&x_2\\ x_1'&x_2'\end{vmatrix}=x_1x_2'-x_2x_1'$ — la definición 3.2.1 desarrollada. ([[Lec12.pdf#page=7|L12, diap. 7]])
