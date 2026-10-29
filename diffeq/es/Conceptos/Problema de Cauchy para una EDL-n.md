---
id: linear-ode-n-cauchy
type: definition
aliases: [definición 3.1.3, datos iniciales para una EDL-n]
tags: [ode/linear-n]
sources: ["[[Lec11b.pdf#page=7]]", "[[Lec11b-es#^s7]]"]
prereqs: ["[[EDO lineal de orden n]]", "[[Problema de Cauchy]]"]
used_in: ["[[Teorema de existencia y unicidad para EDL-n]]"]
status: verified
---
# Problema de Cauchy para una EDL-n

Fijemos $t_0\in(a,b)$ y $n$ números $x_0,x_0',\dots,x_0^{(n-1)}$ (las palabras «$n$ números» están rodeadas en rojo, con «!» encima). ([[Lec11b.pdf#page=7|L11b, diap. 7]])

> [!definition] Definición 3.1.3
> Se llama solución del problema de Cauchy para una EDL-$n$ con datos iniciales $(t_0,x_0,x_0',\dots,x_0^{(n-1)})$ a una solución $\varphi(t)$ tal que
> $$
> \varphi(t_0)=x_0,\quad\varphi'(t_0)=x_0',\quad\dots,\quad\varphi^{(n-1)}(t_0)=x_0^{(n-1)}.
> $$
> ([[Lec11b.pdf#page=7|L11b, diap. 7]])

^def

> [!warning] ⟦T-L11bP07⟧ Índice en la última condición (corrección aceptada, marcada)
> En la diapositiva está impreso $\varphi^{(n-1)}(t_0)=x_0^{(n_1)}$; según la primera línea de la diapositiva debe ser $x_0^{(n-1)}$. ([[Lec11b.pdf#page=7|L11b, diap. 7]])
