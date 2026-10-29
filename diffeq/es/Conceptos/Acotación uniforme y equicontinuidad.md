---
id: uniform-boundedness-equicontinuity
type: definition
aliases: [sucesión uniformemente acotada, sucesión equicontinua, definición 1.4.2, definición 1.4.3]
tags: [ode/peano]
sources: ["[[Lec05.pdf#page=13]]", "[[Lec05-es#^s13]]"]
prereqs: []
used_in: ["[[Lema de Arzelà–Ascoli]]", "[[Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler]]"]
status: verified
---
# Acotación uniforme y equicontinuidad

> [!definition] Definición 1.4.2
> Una sucesión de funciones $\{g_n(t)\}$ se llama **uniformemente acotada** si $\exists N>0$ tal que
> $$
> |g_n(t)|\leqslant N,\qquad\forall n\quad\forall t\in[\alpha,\beta].
> $$
> ([[Lec05.pdf#page=13|L5, diap. 13]])

^def

> [!definition] Definición 1.4.3
> Una sucesión de funciones $\{g_n(t)\}$ se llama **equicontinua** si $\forall\varepsilon>0$ $\exists\delta>0$ tal que $\forall n$ $\forall t,t'\in[\alpha,\beta]$
> $$
> |t-t'|<\delta\ \Rightarrow\ |g_n(t)-g_n(t')|\leqslant\varepsilon.
> $$
> ([[Lec05.pdf#page=13|L5, diap. 13]])

^def2
