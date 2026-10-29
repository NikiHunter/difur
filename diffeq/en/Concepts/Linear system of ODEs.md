---
id: linear-system
type: definition
aliases: [linear system of differential equations, "dx/dt = P(t)x + Q(t)", vector form of a linear system]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=4]]", "[[Lec15-en#^s4]]", "[[Lec15.pdf#page=5]]", "[[Lec15-en#^s5]]", "[[Lec15.pdf#page=6]]", "[[Lec15-en#^s6]]"]
prereqs: ["[[Normal system]]", "[[Vector form of a normal system]]"]
used_in: ["[[Inhomogeneous linear system]]", "[[Homogeneous linear system]]", "[[Existence and uniqueness theorem for linear systems]]"]
status: needs-check
---
# Linear system of ODEs

Chapter 4 of the course is “Linear systems of DEs”. ([[Lec15.pdf#page=4|L15, sl. 4]])

> [!definition] Linear system (slide “§1. Existence and uniqueness”)
> $$
> \begin{aligned}\frac{dx_1}{dt}&=p_{11}(t)x_1+p_{12}(t)x_2+\dots+p_{1n}(t)x_n+q_1(t)\\ \frac{dx_2}{dt}&=p_{21}(t)x_1+p_{22}(t)x_2+\dots+p_{2n}(t)x_n+q_2(t)\\ &\dots\dots\dots\\ \frac{dx_n}{dt}&=p_{n1}(t)x_1+p_{n2}(t)x_2+\dots+p_{nn}(t)x_n+q_n(t)\end{aligned}
> $$
> $x_1,\dots,x_n$ are independent functions ⟦A-L15P05⟧; $p_{11},\dots,p_{nn},q_1,\dots,q_n\in C[a,b]$ are given functions. This is a **linear system** of differential equations. ([[Lec15.pdf#page=5|L15, sl. 5]])

^def

> [!definition] Vector form of a linear system
> $$
> \mathbb{P}(t)=\begin{pmatrix}p_{11}(t)&\dots&p_{1n}(t)\\ \dots&\dots&\dots\\ p_{n1}(t)&\dots&p_{nn}(t)\end{pmatrix},\qquad Q(t)=\begin{pmatrix}q_1\\ \vdots\\ q_n\end{pmatrix},\qquad x(t)=\begin{pmatrix}x_1\\ \vdots\\ x_n\end{pmatrix};
> $$
> $$
> \frac{dx}{dt}=\mathbb{P}(t)x+Q(t)=:f(t,x).
> $$
> ([[Lec15.pdf#page=6|L15, sl. 6]])

^def2

> [!warning] ⟦A-L15P05⟧ “independent functions” (open)
> Probably “unknown functions” is meant — as opposed to the “given” $p_{ij}$, $q_i$. Written as on the slide. ([[Lec15.pdf#page=5|L15, sl. 5]])
