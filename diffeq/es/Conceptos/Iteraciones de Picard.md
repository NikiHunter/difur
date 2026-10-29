---
id: picard-iterations
type: definition
aliases: [aproximaciones sucesivas, iteraciones de Picard]
tags: [ode/picard]
sources: ["[[Lec08.pdf#page=6]]", "[[Lec08-es#^s6]]", "[[Lec08.pdf#page=7]]", "[[Lec08-es#^s7]]"]
prereqs: ["[[Lema de las ecuaciones integrales equivalentes para sistemas]]"]
used_in: ["[[Lema de las propiedades de las iteraciones de Picard]]", "[[Teorema de Picard]]"]
status: verified
---
# Iteraciones de Picard

> [!definition] Aproximaciones de Picard (pizarra)
> Construimos la sucesión de aproximaciones de Picard $\varphi_0(t),\varphi_1(t),\varphi_2(t),\dots,\varphi_m(t),\dots$:
> $$
> \varphi_0(t)\equiv x_0,\qquad\varphi_{m+1}(t):=x_0+\int_{t_0}^{t}f(s,\varphi_m(s))ds\qquad\forall m\ge0,\quad\forall t\in[t_0,t_0+h]
> $$
> $\Rightarrow$ $\exists\{\varphi_m(t)\}$, $m\ge0$. ([[Lec08.pdf#page=7|L8, diap. 7]])

^def

Aquí $R=\{(t,x):|t-t_0|\le a,\ |x-x_0|\le b\}\subset G$, $M\ge\max_R|f|$, $h=\min\{a,\frac bM\}$ proceden del comienzo de la demostración del [[Teorema de Picard|teorema de Picard]]. ([[Lec08.pdf#page=6|L8, diap. 6]])
