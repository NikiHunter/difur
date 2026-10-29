---
id: symmetric-form-integral
type: definition
aliases: [integral of equation (1.2.1), smooth integral, first integral]
tags: [ode/symmetric-form]
sources: ["[[Lec02.pdf#page=19]]", "[[Lec02-en#^s19]]", "[[Lec02.pdf#page=22]]", "[[Lec02-en#^s22]]"]
prereqs: ["[[Equation in symmetric form]]"]
used_in: ["[[General integral]]", "[[Smooth integral theorem]]", "[[Theorem on the integral of an exact equation]]", "[[Theorem on the integral of a separated equation]]"]
status: verified
---
# Integral of an equation in symmetric form

$$
m(x,y)dx+n(x,y)dy=0 \qquad (1.2.1)
$$
([[Lec02.pdf#page=19|L2, sl. 19]])

> [!definition] Definition 1.2.5
> A function $u(x,y)$ is called an **integral** of equation (1.2.1) if
> 1. $u\in C^1(G)$;
> 2. $\begin{vmatrix}\dfrac{\partial u}{\partial x}&\dfrac{\partial u}{\partial y}\\ m&n\end{vmatrix}\equiv0$ in $G$.
>
> ([[Lec02.pdf#page=19|L2, sl. 19]])

^def

> [!definition] Definition 1.2.6
> An integral is called **smooth** if
> $$
> \left|\frac{\partial u}{\partial x}\right|+\left|\frac{\partial u}{\partial y}\right|\neq0\quad\text{in}\quad G.
> $$
> ([[Lec02.pdf#page=19|L2, sl. 19]])

^def2

The determinant written out (board for Theorem 1.2.4): $\dfrac{\partial u}{\partial x}n-\dfrac{\partial u}{\partial y}m\equiv0$. ([[Lec02.pdf#page=22|L2, sl. 22]])

See [[Smooth integral theorem]], [[General integral]].
