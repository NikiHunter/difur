---
id: lipschitz-condition
type: definition
aliases: [Definition 2.3.1, "Lip_x(H)", Lipschitz in x]
tags: [ode/lipschitz]
sources: ["[[Lec07.pdf#page=4]]", "[[Lec07-en#^s4]]"]
prereqs: ["[[Vector norms]]"]
used_in: ["[[Local Lipschitz condition]]", "[[Theorem on Lipschitz functions on compact sets]]"]
status: verified
---
# Lipschitz condition

Consider $f:G\subset\mathbb{R}^{m+1}_{t,x}\to\mathbb{R}^m$. Let $H\subset G$. ([[Lec07.pdf#page=4|L7, sl. 4]])

> [!definition] Definition 2.3.1
> We say that a function $f$ satisfies the **Lipschitz condition in the variable $x$ in $H$**
> $$
> f\in\mathrm{Lip}_x(H),
> $$
> if $\exists L>0$ $\forall(t,x^1),(t,x^2)\in H$
> $$
> |f(t,x^1)-f(t,x^2)|\leqslant L|x^1-x^2|.
> $$
> ([[Lec07.pdf#page=4|L7, sl. 4]])

^def

The figure on the slide: the set $H$ and two points $(t,x_1)$, $(t,x_2)$ on one vertical line $t=\mathrm{const}$ — the values are compared at the same $t$. ([[Lec07.pdf#page=4|L7, sl. 4]])
