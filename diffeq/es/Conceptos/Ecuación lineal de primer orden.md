---
id: linear-first-order
type: definition
aliases: [ecuación lineal, "y' = p(x)y + q(x)", EDO lineal de primer orden]
tags: [ode/first-order-methods]
sources: ["[[Lec04.pdf#page=4]]", "[[Lec04-es#^s4]]"]
prereqs: ["[[EDO de primer orden resuelta respecto a la derivada]]", "[[Problema de Cauchy]]"]
used_in: ["[[Resolución de la ecuación lineal de primer orden]]", "[[Ejemplo — método de Lagrange para un sistema con n = 1]]"]
status: verified
---
# Ecuación lineal de primer orden

> [!definition] Ecuación lineal (según la diapositiva)
> $$
> G=(a,b)\times\mathbb{R},\qquad p,q\in C(a,b),\qquad \boxed{y'=p(x)y+q(x)}
> $$
> (en la figura $G$ es la franja vertical $a<x<b$). ([[Lec04.pdf#page=4|L4, diap. 4]])

^def

> [!theorem] Fórmulas de la solución (según la diapositiva)
> La solución general de la ecuación lineal viene dada por la fórmula
> $$
> y=e^{\int p(x)dx}\Bigl(C+\int e^{-\int p(x)dx}q(x)dx\Bigr).
> $$
> La solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ para la ecuación lineal viene dada por la fórmula
> $$
> y=e^{\int_{x_0}^{x}p(t)dt}\Bigl(y_0+\int_{x_0}^{x}e^{-\int_{x_0}^{s}p(t)dt}q(s)ds\Bigr).
> $$
> ([[Lec04.pdf#page=4|L4, diap. 4]])

^thm

Véase la deducción de la fórmula de la solución general: [[Resolución de la ecuación lineal de primer orden]].

> [!gap] La fórmula del problema de Cauchy no se deduce en las diapositivas
> En las pizarras solo se deduce la fórmula de la solución general; la fórmula del problema de Cauchy se da sin deducción.
