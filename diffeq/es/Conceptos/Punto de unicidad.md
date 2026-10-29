---
id: uniqueness-point
type: definition
aliases: [punto de unicidad de la ecuación (1.1.1), definición 1.1.5, definición 2.5.1]
tags: [ode/first-order, ode/uniqueness]
sources: ["[[Lec01.pdf#page=12]]", "[[Lec01-es#^s12]]", "[[Lec01.pdf#page=13]]", "[[Lec01-es#^s13]]", "[[Lec09.pdf#page=11]]", "[[Lec09-es#^s11]]"]
prereqs: ["[[Problema de Cauchy]]"]
used_in: ["[[Dominio de unicidad]]", "[[Solución singular]]", "[[Ejemplo — falta de unicidad para y′ = 2√y]]", "[[Teorema de unicidad para EDO de primer orden]]", "[[Punto de unicidad de una ecuación en forma simétrica]]"]
status: verified
---
# Punto de unicidad

> [!definition] Definición 1.1.5
> Un punto $(x_0,y_0)$ se llama **punto de unicidad** de la ecuación (1.1.1) si para cualesquiera dos soluciones $y_1(x)$ y $y_2(x)$ del problema de Cauchy con datos iniciales $(x_0,y_0)$ existe un intervalo $(\alpha,\beta)\ni x_0$ tal que
> $$
> y_1(x)\equiv y_2(x)\quad\text{en}\quad(\alpha,\beta).
> $$
> ([[Lec01.pdf#page=12|L1, diap. 12]])

^def

En la figura de la diapositiva: los intervalos $(a_1,b_1)$ y $(a_2,b_2)$ de las dos soluciones y el intervalo $(\alpha,\beta)\ni x_0$ dentro de su intersección. ([[Lec01.pdf#page=12|L1, diap. 12]])

Ejemplo: [[Ejemplo — falta de unicidad para y′ = 2√y]] — allí el punto $(0,0)$ no es un punto de unicidad. ([[Lec01.pdf#page=13|L1, diap. 13]])

> [!definition] Definición 2.5.1 (para un sistema normal)
> Consideremos un sistema normal $\dfrac{dx}{dt}=f(t,x)$, $G\subset\mathbb{R}^{n+1}_{t,x}$. Un punto $(t_0,x_0)$ es un **punto de unicidad** si para cualesquiera $\varphi_1(t)$, $\varphi_2(t)$, soluciones del problema de Cauchy con datos iniciales $(t_0,x_0)$, existe un intervalo $(\alpha,\beta)\ni t_0$ tal que
> $$
> \varphi_1(t)\equiv\varphi_2(t)\qquad\forall t\in(\alpha,\beta).
> $$
> ([[Lec09.pdf#page=11|L9, diap. 11]])

^def-system

En la figura de la definición 2.5.1: dos soluciones en $(a_1,b_1)$ y $(a_2,b_2)$ que coinciden en $(\alpha,\beta)\ni t_0$. ([[Lec09.pdf#page=11|L9, diap. 11]])

Véase también [[Dominio de unicidad]].
