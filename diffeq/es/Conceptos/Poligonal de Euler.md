---
id: euler-polygon
type: definition
aliases: [poligonales de Euler, quebrada de Euler, g(t)]
tags: [ode/peano]
sources: ["[[Lec05.pdf#page=6]]", "[[Lec05-es#^s6]]", "[[Lec05.pdf#page=7]]", "[[Lec05-es#^s7]]"]
prereqs: ["[[EDO de primer orden resuelta respecto a la derivada]]"]
used_in: ["[[Lema de la desigualdad para poligonales de Euler]]", "[[Lema de las propiedades de las poligonales de Euler]]", "[[Teorema de Peano]]"]
status: verified
---
# Poligonal de Euler

Se construye en la demostración del [[Teorema de Peano|teorema de Peano]] sobre una partición $t_0<t_1<t_2<\dots<t_k=t_0+h$ del segmento $[t_0,t_0+h]$ (la figura de la pizarra es una poligonal con nodos $t_0,t_1,t_2,\dots,t_k$). ([[Lec05.pdf#page=6|L5, diap. 6]])

> [!definition] Poligonal de Euler (según la diapositiva)
> $$
> g(t)=\begin{cases}x_0+f(t_0,x_0)(t-t_0), & t\in[t_0,t_1]\\ g(t_1)+f(t_1,g(t_1))(t-t_1), & t\in[t_1,t_2]\\ \dots\dots\dots & \dots\\ g(t_m)+f(t_m,g(t_m))(t-t_m), & t\in[t_m,t_{m+1}]\end{cases}
> $$
> Convenimos en que $g'(t_0)=f(t_0,x_0)$, $g'(t_k)=f(t_k,g(t_k))$.
>
> Hemos definido la función $g'(t)$. Por supuesto, no será continua (tendrá saltos en los puntos $t_0,t_1,\dots$). ([[Lec05.pdf#page=7|L5, diap. 7]])

^def

![[Lec05_с06_ломаная_Эйлера.png]]
