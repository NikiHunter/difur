---
id: picard-iterations
type: definition
aliases: [successive approximations, Picard iterations]
tags: [ode/picard]
sources: ["[[Lec08.pdf#page=6]]", "[[Lec08-en#^s6]]", "[[Lec08.pdf#page=7]]", "[[Lec08-en#^s7]]"]
prereqs: ["[[Lemma on equivalent integral equations for systems]]"]
used_in: ["[[Lemma on properties of Picard iterates]]", "[[Picard's theorem]]"]
status: verified
---
# Picard iterates

> [!definition] Picard approximations (board)
> We construct the sequence of Picard approximations $\varphi_0(t),\varphi_1(t),\varphi_2(t),\dots,\varphi_m(t),\dots$:
> $$
> \varphi_0(t)\equiv x_0,\qquad\varphi_{m+1}(t):=x_0+\int_{t_0}^{t}f(s,\varphi_m(s))ds\qquad\forall m\ge0,\quad\forall t\in[t_0,t_0+h]
> $$
> $\Rightarrow$ $\exists\{\varphi_m(t)\}$, $m\ge0$. ([[Lec08.pdf#page=7|L8, sl. 7]])

^def

Here $R=\{(t,x):|t-t_0|\le a,\ |x-x_0|\le b\}\subset G$, $M\ge\max_R|f|$, $h=\min\{a,\frac bM\}$ come from the beginning of the proof of [[Picard's theorem|Picard's theorem]]. ([[Lec08.pdf#page=6|L8, sl. 6]])
