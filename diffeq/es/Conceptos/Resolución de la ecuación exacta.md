---
id: exact-equation-method
type: method
aliases: [fórmula de la integral de una ecuación exacta]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=10]]", "[[Lec03-es#^s10]]", "[[Lec03.pdf#page=14]]", "[[Lec03-es#^s14]]"]
prereqs: ["[[Ecuación exacta]]", "[[Criterio de ecuación exacta]]"]
used_in: ["[[Método del factor integrante]]"]
status: verified
---
# Resolución de la ecuación exacta

Se aplica a una [[Ecuación exacta|ecuación exacta]] (1.3.1) $m\,dx+n\,dy=0$ en $G=(a,b)\times(\alpha,\beta)$. ([[Lec03.pdf#page=14|L3, diap. 14]])

> [!tip] Algoritmo
> 1. Comprobar el criterio $\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}$ en $G$ ([[Criterio de ecuación exacta|teorema 1.3.3]], $m,n\in C^1(G)$). ([[Lec03.pdf#page=10|L3, diap. 10]])
> 2. La solución del problema de Cauchy con datos iniciales $(x_0,y_0)\in G$ para la ecuación (1.3.1) se halla con las fórmulas
> $$
> u(x,y)=\int_{x_0}^{x}m(s,y)ds+\int_{y_0}^{y}n(x_0,t)dt
> $$
> o
> $$
> u(x,y)=\int_{x_0}^{x}m(s,y_0)ds+\int_{y_0}^{y}n(x,t)dt,
> $$
> donde $x_0\in(a,b)$, $y_0\in(\alpha,\beta)$. ([[Lec03.pdf#page=14|L3, diap. 14]])

^algo

> [!external] Complemento fuera del material de las clases
> Para obtener la solución del problema de Cauchy en forma explícita se escribe $u(x,y)=u(x_0,y_0)$ (para estas fórmulas $u(x_0,y_0)=0$) y, si es posible, se despeja $y$ — compárese con el [[Teorema de la integral suave|teorema 1.2.4]].
> Estado: needs-check; esto no aparece en las diapositivas.
