---
id: normal-system-solution
type: definition
aliases: [Definition 2.1.3, Definition 2.2.2, solution of system (2.1.1)]
tags: [ode/normal-systems]
sources: ["[[Lec06.pdf#page=6]]", "[[Lec06-en#^s6]]", "[[Lec06.pdf#page=15]]", "[[Lec06-en#^s15]]"]
prereqs: ["[[Normal system]]", "[[Vector form of a normal system]]"]
used_in: ["[[Cauchy problem for a normal system]]", "[[Extension of a solution]]", "[[Reducing an ODE of order m to a normal system]]"]
status: verified
---
# Solution of a normal system

> [!definition] Definition 2.1.3 (componentwise)
> A solution of the normal system (2.1.1) on $(a,b)$ is a collection of functions $x_1(t),\dots,x_m(t)$ such that
> 1. $x_1(t),\dots,x_m(t)$ are differentiable;
> 2. $(t,x_1(t),\dots,x_m(t))\in G$, $\forall t\in(a,b)$;
> 3. $\dfrac{dx_i}{dt}=f_i(t,x_1(t),\dots,x_m(t))$, $\forall t\in(a,b)$, $\forall i=1,\dots,m$.
>
> ([[Lec06.pdf#page=6|L6, sl. 6]])

^def

> [!definition] Definition 2.2.2 (in vector notation)
> A solution of the normal system $\dfrac{dx}{dt}=f(t,x)$ is a vector function $x:(a,b)\to\mathbb{R}^m$ such that
> 1. $x(t)$ is differentiable on $(a,b)$,
> 2. $(t,x(t))\in G$,
> 3. $\dfrac{dx}{dt}=f(t,x)$ $\forall t\in(a,b)$.
>
> ([[Lec06.pdf#page=15|L6, sl. 15]])

^def2
