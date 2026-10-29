---
id: linear-ode-n
type: definition
aliases: [LDE-n, Definition 3.1.1, Definition 3.1.2, solution of an LDE-n, higher-order linear DEs]
tags: [ode/linear-n]
sources: ["[[Lec11b.pdf#page=4]]", "[[Lec11b-en#^s4]]", "[[Lec11b.pdf#page=5]]", "[[Lec11b-en#^s5]]", "[[Lec11b.pdf#page=6]]", "[[Lec11b-en#^s6]]", "[[Lec11b.pdf#page=11]]", "[[Lec11b-en#^s11]]"]
prereqs: ["[[ODE of order m]]"]
used_in: ["[[Cauchy problem for an LDE-n]]", "[[Inhomogeneous linear equation of order n]]", "[[Homogeneous linear equation of order n]]", "[[Example — LDE-3]]"]
status: needs-check
---
# Linear ODE of order n

Chapter 3 of the course is “Higher-order linear DEs”. ([[Lec11b.pdf#page=4|L11b, sl. 4]])

> [!definition] Definition 3.1.1
> A linear DE of order $n$ (**LDE-$n$**) is an expression
> $$
> x^{(n)}(t)+p_1(t)x^{(n-1)}(t)+\dots+p_n(t)x(t)=q(t),
> $$
> where $p_1(t),\dots,p_n(t)\in C([a,b])$ are given functions. ([[Lec11b.pdf#page=5|L11b, sl. 5]])

^def

> [!definition] Definition 3.1.2
> A function $\varphi(t)$ is called **a solution of the LDE-$n$ on $(\alpha,\beta)$** if
> 1. $\varphi\in C^n((\alpha,\beta))$,
> 2. $\varphi^{(n)}(t)+p_1(t)\varphi^{(n-1)}(t)+\dots+p_n(t)\varphi(t)\equiv q(t)$, $\forall t\in(\alpha,\beta)$,
> 3. $(t,\varphi(t))\in G=(\alpha,\beta)\times\mathbb{R}$.
>
> ([[Lec11b.pdf#page=5|L11b, sl. 5]])

^def2

> [!warning] ⟦M-L11bP05⟧ Inconsistent intervals (open)
> The coefficients are given on the closed interval $[a,b]$, the solution on $(\alpha,\beta)$, while [[Existence and uniqueness theorem for LDE-n|Theorem 3.1.1]] uses the interval $(a,b)$; the definition says nothing about continuity of $q(t)$, although the proof uses $\mathbb{Q}\in C((a,b))$ ([[Lec11b.pdf#page=11|L11b, sl. 11]]). Written as on the slide. ([[Lec11b.pdf#page=5|L11b, sl. 5]])

Remark (board): for an ODE $(t,\varphi(t))\in G\subset\mathbb{R}^2$ is an arbitrary domain; for an LDE-$n$ $G=(\alpha,\beta)\times\mathbb{R}\subset\mathbb{R}^2$ is a vertical strip. ([[Lec11b.pdf#page=6|L11b, sl. 6]])

Example: [[Example — LDE-3]].
