---
id: general-solution
type: definition
aliases: [particular solution, general solution in G]
tags: [ode/first-order]
sources: ["[[Lec01.pdf#page=9]]", "[[Lec01-en#^s9]]", "[[Lec01.pdf#page=14]]", "[[Lec01-en#^s14]]"]
prereqs: ["[[Cauchy problem]]"]
used_in: ["[[Example — Cauchy problem for y′ = 2]]"]
status: verified
---
# General solution

> [!definition] Definition 1.1.7
> $\Phi(x,c)$ is called a **general solution** in $G$ if
> 1. for every fixed $c$, $\Phi(x,c)$ is a solution;
> 2. $\forall(x_0,y_0)\in G$ there exists $c_0$ such that $\Phi(x,c_0)$ is a solution of the Cauchy problem with initial data $(x_0,y_0)$.
>
> ([[Lec01.pdf#page=14|L1, sl. 14]])

^def

> [!definition] Particular solution
> If there is a general solution, then $\Phi(x,c_0)$ is a **particular solution**. ([[Lec01.pdf#page=14|L1, sl. 14]])

^def2

Example: for $y'=2$ the general solution is $y=2x+c$, $c\in\mathbb{R}$; the condition $y(0)=4$ singles out the particular solution $y=2x+4$ — see [[Example — Cauchy problem for y′ = 2]]. ([[Lec01.pdf#page=9|L1, sl. 9]])
