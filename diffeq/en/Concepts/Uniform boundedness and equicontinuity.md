---
id: uniform-boundedness-equicontinuity
type: definition
aliases: [uniformly bounded sequence, equicontinuous sequence, Definition 1.4.2, Definition 1.4.3]
tags: [ode/peano]
sources: ["[[Lec05.pdf#page=13]]", "[[Lec05-en#^s13]]"]
prereqs: []
used_in: ["[[Arzelà–Ascoli lemma]]", "[[Lemma on uniform boundedness and equicontinuity of Euler polygons]]"]
status: verified
---
# Uniform boundedness and equicontinuity

> [!definition] Definition 1.4.2
> A sequence of functions $\{g_n(t)\}$ is called **uniformly bounded** if $\exists N>0$ such that
> $$
> |g_n(t)|\leqslant N,\qquad\forall n\quad\forall t\in[\alpha,\beta].
> $$
> ([[Lec05.pdf#page=13|L5, sl. 13]])

^def

> [!definition] Definition 1.4.3
> A sequence of functions $\{g_n(t)\}$ is called **equicontinuous** if $\forall\varepsilon>0$ $\exists\delta>0$ such that $\forall n$ $\forall t,t'\in[\alpha,\beta]$
> $$
> |t-t'|<\delta\ \Rightarrow\ |g_n(t)-g_n(t')|\leqslant\varepsilon.
> $$
> ([[Lec05.pdf#page=13|L5, sl. 13]])

^def2
