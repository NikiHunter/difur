---
id: exact-equation
type: definition
aliases: [exact equations, equation in total differentials, equation (1.3.1), total differential]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=8]]", "[[Lec03-en#^s8]]", "[[Lec03.pdf#page=9]]", "[[Lec03-en#^s9]]"]
prereqs: ["[[Equation in symmetric form]]"]
used_in: ["[[Integrating factor]]", "[[Criterion for an exact equation]]", "[[Solving an exact equation]]", "[[Theorem on the integral of an exact equation]]"]
status: verified
---
# Exact equation

$$
m(x,y)dx+n(x,y)dy=0,\qquad m,n\in C(G) \qquad (1.3.1)
$$
([[Lec03.pdf#page=8|L3, sl. 8]])

> [!definition] Definition 1.3.1
> Equation (1.3.1) is called an **exact equation** (an equation in total differentials) if $\exists$ a function $u(x,y)\in C^1(G)$ such that
> $$
> \frac{\partial u}{\partial x}=m,\qquad\frac{\partial u}{\partial y}=n.
> $$
> ([[Lec03.pdf#page=8|L3, sl. 8]])

^def

> [!tip] Remark (board)
> $du=\dfrac{\partial u}{\partial x}dx+\dfrac{\partial u}{\partial y}dy$ is the total differential of the function $u$. ([[Lec03.pdf#page=9|L3, sl. 9]])

See [[Theorem on the integral of an exact equation]], [[Criterion for an exact equation]], [[Solving an exact equation]].
