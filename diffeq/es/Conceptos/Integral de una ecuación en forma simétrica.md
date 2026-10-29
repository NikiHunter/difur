---
id: symmetric-form-integral
type: definition
aliases: [integral de la ecuación (1.2.1), integral suave, integral primera]
tags: [ode/symmetric-form]
sources: ["[[Lec02.pdf#page=19]]", "[[Lec02-es#^s19]]", "[[Lec02.pdf#page=22]]", "[[Lec02-es#^s22]]"]
prereqs: ["[[Ecuación en forma simétrica]]"]
used_in: ["[[Integral general]]", "[[Teorema de la integral suave]]", "[[Teorema de la integral de una ecuación exacta]]", "[[Teorema de la integral de una ecuación con variables separadas]]"]
status: verified
---
# Integral de una ecuación en forma simétrica

$$
m(x,y)dx+n(x,y)dy=0 \qquad (1.2.1)
$$
([[Lec02.pdf#page=19|L2, diap. 19]])

> [!definition] Definición 1.2.5
> Una función $u(x,y)$ se llama **integral** de la ecuación (1.2.1) si
> 1. $u\in C^1(G)$;
> 2. $\begin{vmatrix}\dfrac{\partial u}{\partial x}&\dfrac{\partial u}{\partial y}\\ m&n\end{vmatrix}\equiv0$ en $G$.
>
> ([[Lec02.pdf#page=19|L2, diap. 19]])

^def

> [!definition] Definición 1.2.6
> Una integral se llama **suave** si
> $$
> \left|\frac{\partial u}{\partial x}\right|+\left|\frac{\partial u}{\partial y}\right|\neq0\quad\text{en}\quad G.
> $$
> ([[Lec02.pdf#page=19|L2, diap. 19]])

^def2

El determinante desarrollado (pizarra del teorema 1.2.4): $\dfrac{\partial u}{\partial x}n-\dfrac{\partial u}{\partial y}m\equiv0$. ([[Lec02.pdf#page=22|L2, diap. 22]])

Véase [[Teorema de la integral suave]], [[Integral general]].
