---
id: linear-first-order
type: definition
aliases: [linear equation, "y' = p(x)y + q(x)", first-order linear ODE]
tags: [ode/first-order-methods]
sources: ["[[Lec04.pdf#page=4]]", "[[Lec04-en#^s4]]"]
prereqs: ["[[First-order ODE solved for the derivative]]", "[[Cauchy problem]]"]
used_in: ["[[Solving a first-order linear equation]]", "[[Example — Lagrange's method for a system with n = 1]]"]
status: verified
---
# First-order linear equation

> [!definition] Linear equation (from the slide)
> $$
> G=(a,b)\times\mathbb{R},\qquad p,q\in C(a,b),\qquad \boxed{y'=p(x)y+q(x)}
> $$
> (in the figure $G$ is the vertical strip $a<x<b$). ([[Lec04.pdf#page=4|L4, sl. 4]])

^def

> [!theorem] Solution formulas (from the slide)
> The general solution of the linear equation is given by the formula
> $$
> y=e^{\int p(x)dx}\Bigl(C+\int e^{-\int p(x)dx}q(x)dx\Bigr).
> $$
> The solution of the Cauchy problem with initial data $(x_0,y_0)$ for the linear equation is given by the formula
> $$
> y=e^{\int_{x_0}^{x}p(t)dt}\Bigl(y_0+\int_{x_0}^{x}e^{-\int_{x_0}^{s}p(t)dt}q(s)ds\Bigr).
> $$
> ([[Lec04.pdf#page=4|L4, sl. 4]])

^thm

See the derivation of the general-solution formula: [[Solving a first-order linear equation]].

> [!gap] The formula for the Cauchy problem is not derived on the slides
> The boards derive only the general-solution formula; the formula for the Cauchy problem is given without derivation.
