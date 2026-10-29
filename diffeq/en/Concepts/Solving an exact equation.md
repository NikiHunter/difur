---
id: exact-equation-method
type: method
aliases: [formula for the integral of an exact equation]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=10]]", "[[Lec03-en#^s10]]", "[[Lec03.pdf#page=14]]", "[[Lec03-en#^s14]]"]
prereqs: ["[[Exact equation]]", "[[Criterion for an exact equation]]"]
used_in: ["[[Integrating factor method]]"]
status: verified
---
# Solving an exact equation

Applies to an [[Exact equation|exact equation]] (1.3.1) $m\,dx+n\,dy=0$ in $G=(a,b)\times(\alpha,\beta)$. ([[Lec03.pdf#page=14|L3, sl. 14]])

> [!tip] Algorithm
> 1. Check the test $\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}$ in $G$ ([[Criterion for an exact equation|Theorem 1.3.3]], $m,n\in C^1(G)$). ([[Lec03.pdf#page=10|L3, sl. 10]])
> 2. The solution of the Cauchy problem with initial data $(x_0,y_0)\in G$ for equation (1.3.1) is found by the formulas
> $$
> u(x,y)=\int_{x_0}^{x}m(s,y)ds+\int_{y_0}^{y}n(x_0,t)dt
> $$
> or
> $$
> u(x,y)=\int_{x_0}^{x}m(s,y_0)ds+\int_{y_0}^{y}n(x,t)dt,
> $$
> where $x_0\in(a,b)$, $y_0\in(\alpha,\beta)$. ([[Lec03.pdf#page=14|L3, sl. 14]])

^algo

> [!external] Addition beyond the lecture material
> To get the solution of the Cauchy problem explicitly, one writes $u(x,y)=u(x_0,y_0)$ (for these formulas $u(x_0,y_0)=0$) and, if possible, solves for $y$ — compare [[Smooth integral theorem|Theorem 1.2.4]].
> Status: needs-check; this is not in the slides.
