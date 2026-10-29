---
id: linear-ode-n-cauchy
type: definition
aliases: [Definition 3.1.3, initial data for an LDE-n]
tags: [ode/linear-n]
sources: ["[[Lec11b.pdf#page=7]]", "[[Lec11b-en#^s7]]"]
prereqs: ["[[Linear ODE of order n]]", "[[Cauchy problem]]"]
used_in: ["[[Existence and uniqueness theorem for LDE-n]]"]
status: verified
---
# Cauchy problem for an LDE-n

Fix $t_0\in(a,b)$ and $n$ numbers $x_0,x_0',\dots,x_0^{(n-1)}$ (the words “$n$ numbers” are circled in red, with “!” above them). ([[Lec11b.pdf#page=7|L11b, sl. 7]])

> [!definition] Definition 3.1.3
> A solution of the Cauchy problem for an LDE-$n$ with initial data $(t_0,x_0,x_0',\dots,x_0^{(n-1)})$ is a solution $\varphi(t)$ such that
> $$
> \varphi(t_0)=x_0,\quad\varphi'(t_0)=x_0',\quad\dots,\quad\varphi^{(n-1)}(t_0)=x_0^{(n-1)}.
> $$
> ([[Lec11b.pdf#page=7|L11b, sl. 7]])

^def

> [!warning] ⟦T-L11bP07⟧ Index in the last condition (fix adopted, marked)
> The slide prints $\varphi^{(n-1)}(t_0)=x_0^{(n_1)}$; by the first line of the slide it should be $x_0^{(n-1)}$. ([[Lec11b.pdf#page=7|L11b, sl. 7]])
