---
id: exact-equation
type: definition
aliases: [ecuaciones exactas, ecuación en diferenciales totales, ecuación (1.3.1), diferencial total]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=8]]", "[[Lec03-es#^s8]]", "[[Lec03.pdf#page=9]]", "[[Lec03-es#^s9]]"]
prereqs: ["[[Ecuación en forma simétrica]]"]
used_in: ["[[Factor integrante]]", "[[Criterio de ecuación exacta]]", "[[Resolución de la ecuación exacta]]", "[[Teorema de la integral de una ecuación exacta]]"]
status: verified
---
# Ecuación exacta

$$
m(x,y)dx+n(x,y)dy=0,\qquad m,n\in C(G) \qquad (1.3.1)
$$
([[Lec03.pdf#page=8|L3, diap. 8]])

> [!definition] Definición 1.3.1
> La ecuación (1.3.1) se llama **ecuación exacta** (ecuación en diferenciales totales) si $\exists$ una función $u(x,y)\in C^1(G)$ tal que
> $$
> \frac{\partial u}{\partial x}=m,\qquad\frac{\partial u}{\partial y}=n.
> $$
> ([[Lec03.pdf#page=8|L3, diap. 8]])

^def

> [!tip] Observación (pizarra)
> $du=\dfrac{\partial u}{\partial x}dx+\dfrac{\partial u}{\partial y}dy$ es la diferencial total de la función $u$. ([[Lec03.pdf#page=9|L3, diap. 9]])

Véase [[Teorema de la integral de una ecuación exacta]], [[Criterio de ecuación exacta]], [[Resolución de la ecuación exacta]].
