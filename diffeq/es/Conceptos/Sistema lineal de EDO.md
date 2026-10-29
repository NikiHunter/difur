---
id: linear-system
type: definition
aliases: [sistema lineal de ecuaciones diferenciales, "dx/dt = P(t)x + Q(t)", forma vectorial de un sistema lineal]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=4]]", "[[Lec15-es#^s4]]", "[[Lec15.pdf#page=5]]", "[[Lec15-es#^s5]]", "[[Lec15.pdf#page=6]]", "[[Lec15-es#^s6]]"]
prereqs: ["[[Sistema normal]]", "[[Forma vectorial de un sistema normal]]"]
used_in: ["[[Sistema lineal no homogéneo]]", "[[Sistema lineal homogéneo]]", "[[Teorema de existencia y unicidad para sistemas lineales]]"]
status: needs-check
---
# Sistema lineal de EDO

El capítulo 4 del curso es «Sistemas lineales de ED». ([[Lec15.pdf#page=4|L15, diap. 4]])

> [!definition] Sistema lineal (diapositiva «§1. Existencia y unicidad»)
> $$
> \begin{aligned}\frac{dx_1}{dt}&=p_{11}(t)x_1+p_{12}(t)x_2+\dots+p_{1n}(t)x_n+q_1(t)\\ \frac{dx_2}{dt}&=p_{21}(t)x_1+p_{22}(t)x_2+\dots+p_{2n}(t)x_n+q_2(t)\\ &\dots\dots\dots\\ \frac{dx_n}{dt}&=p_{n1}(t)x_1+p_{n2}(t)x_2+\dots+p_{nn}(t)x_n+q_n(t)\end{aligned}
> $$
> $x_1,\dots,x_n$ son funciones independientes ⟦A-L15P05⟧; $p_{11},\dots,p_{nn},q_1,\dots,q_n\in C[a,b]$ son funciones dadas. Esto es un **sistema lineal** de ecuaciones diferenciales. ([[Lec15.pdf#page=5|L15, diap. 5]])

^def

> [!definition] Forma vectorial de un sistema lineal
> $$
> \mathbb{P}(t)=\begin{pmatrix}p_{11}(t)&\dots&p_{1n}(t)\\ \dots&\dots&\dots\\ p_{n1}(t)&\dots&p_{nn}(t)\end{pmatrix},\qquad Q(t)=\begin{pmatrix}q_1\\ \vdots\\ q_n\end{pmatrix},\qquad x(t)=\begin{pmatrix}x_1\\ \vdots\\ x_n\end{pmatrix};
> $$
> $$
> \frac{dx}{dt}=\mathbb{P}(t)x+Q(t)=:f(t,x).
> $$
> ([[Lec15.pdf#page=6|L15, diap. 6]])

^def2

> [!warning] ⟦A-L15P05⟧ «funciones independientes» (abierto)
> Probablemente se quiere decir «funciones incógnita», por oposición a las «dadas» $p_{ij}$, $q_i$. Se transcribe como en la diapositiva. ([[Lec15.pdf#page=5|L15, diap. 5]])
