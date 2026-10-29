---
id: lipschitz-condition
type: definition
aliases: [definición 2.3.1, "Lip_x(H)", lipschitziana en x]
tags: [ode/lipschitz]
sources: ["[[Lec07.pdf#page=4]]", "[[Lec07-es#^s4]]"]
prereqs: ["[[Normas vectoriales]]"]
used_in: ["[[Condición de Lipschitz local]]", "[[Teorema de las funciones lipschitzianas en compactos]]"]
status: verified
---
# Condición de Lipschitz

Consideremos $f:G\subset\mathbb{R}^{m+1}_{t,x}\to\mathbb{R}^m$. Sea $H\subset G$. ([[Lec07.pdf#page=4|L7, diap. 4]])

> [!definition] Definición 2.3.1
> Diremos que una función $f$ satisface la **condición de Lipschitz respecto a la variable $x$ en $H$**
> $$
> f\in\mathrm{Lip}_x(H),
> $$
> si $\exists L>0$ $\forall(t,x^1),(t,x^2)\in H$
> $$
> |f(t,x^1)-f(t,x^2)|\leqslant L|x^1-x^2|.
> $$
> ([[Lec07.pdf#page=4|L7, diap. 4]])

^def

En la figura de la diapositiva: el conjunto $H$ y dos puntos $(t,x_1)$, $(t,x_2)$ sobre una misma vertical $t=\mathrm{const}$ — se comparan los valores para el mismo $t$. ([[Lec07.pdf#page=4|L7, diap. 4]])
