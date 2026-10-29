---
id: euler-polygon
type: definition
aliases: [Euler polygons, Euler broken line, g(t)]
tags: [ode/peano]
sources: ["[[Lec05.pdf#page=6]]", "[[Lec05-en#^s6]]", "[[Lec05.pdf#page=7]]", "[[Lec05-en#^s7]]"]
prereqs: ["[[First-order ODE solved for the derivative]]"]
used_in: ["[[Lemma on the inequality for Euler polygons]]", "[[Lemma on properties of Euler polygons]]", "[[Peano's theorem]]"]
status: verified
---
# Euler polygon

Built in the proof of [[Peano's theorem|Peano's theorem]] on a partition $t_0<t_1<t_2<\dots<t_k=t_0+h$ of the interval $[t_0,t_0+h]$ (the figure on the board is a polygon with nodes $t_0,t_1,t_2,\dots,t_k$). ([[Lec05.pdf#page=6|L5, sl. 6]])

> [!definition] Euler polygon (from the slide)
> $$
> g(t)=\begin{cases}x_0+f(t_0,x_0)(t-t_0), & t\in[t_0,t_1]\\ g(t_1)+f(t_1,g(t_1))(t-t_1), & t\in[t_1,t_2]\\ \dots\dots\dots & \dots\\ g(t_m)+f(t_m,g(t_m))(t-t_m), & t\in[t_m,t_{m+1}]\end{cases}
> $$
> We set $g'(t_0)=f(t_0,x_0)$, $g'(t_k)=f(t_k,g(t_k))$.
>
> We have defined the function $g'(t)$. Of course, it is not continuous (it has jumps at the points $t_0,t_1,\dots$). ([[Lec05.pdf#page=7|L5, sl. 7]])

^def

![[Lec05_с06_ломаная_Эйлера.png]]
