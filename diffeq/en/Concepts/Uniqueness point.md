---
id: uniqueness-point
type: definition
aliases: [uniqueness point for equation (1.1.1), Definition 1.1.5, Definition 2.5.1]
tags: [ode/first-order, ode/uniqueness]
sources: ["[[Lec01.pdf#page=12]]", "[[Lec01-en#^s12]]", "[[Lec01.pdf#page=13]]", "[[Lec01-en#^s13]]", "[[Lec09.pdf#page=11]]", "[[Lec09-en#^s11]]"]
prereqs: ["[[Cauchy problem]]"]
used_in: ["[[Uniqueness domain]]", "[[Singular solution]]", "[[Example — non-uniqueness for y′ = 2√y]]", "[[Uniqueness theorem for first-order ODEs]]", "[[Uniqueness point of an equation in symmetric form]]"]
status: verified
---
# Uniqueness point

> [!definition] Definition 1.1.5
> A point $(x_0,y_0)$ is called a **uniqueness point** for equation (1.1.1) if for any two solutions $y_1(x)$ and $y_2(x)$ of the Cauchy problem with initial data $(x_0,y_0)$ there is an interval $(\alpha,\beta)\ni x_0$ such that
> $$
> y_1(x)\equiv y_2(x)\quad\text{on}\quad(\alpha,\beta).
> $$
> ([[Lec01.pdf#page=12|L1, sl. 12]])

^def

The figure on the slide: the intervals $(a_1,b_1)$ and $(a_2,b_2)$ of the two solutions and the interval $(\alpha,\beta)\ni x_0$ inside their intersection. ([[Lec01.pdf#page=12|L1, sl. 12]])

Example: [[Example — non-uniqueness for y′ = 2√y]] — there the point $(0,0)$ is not a uniqueness point. ([[Lec01.pdf#page=13|L1, sl. 13]])

> [!definition] Definition 2.5.1 (for a normal system)
> Consider a normal system $\dfrac{dx}{dt}=f(t,x)$, $G\subset\mathbb{R}^{n+1}_{t,x}$. A point $(t_0,x_0)$ is a **uniqueness point** if for any $\varphi_1(t)$, $\varphi_2(t)$, solutions of the Cauchy problem with initial data $(t_0,x_0)$, there exists an interval $(\alpha,\beta)\ni t_0$ such that
> $$
> \varphi_1(t)\equiv\varphi_2(t)\qquad\forall t\in(\alpha,\beta).
> $$
> ([[Lec09.pdf#page=11|L9, sl. 11]])

^def-system

The figure for Definition 2.5.1: two solutions on $(a_1,b_1)$ and $(a_2,b_2)$ that coincide on $(\alpha,\beta)\ni t_0$. ([[Lec09.pdf#page=11|L9, sl. 11]])

See also [[Uniqueness domain]].
