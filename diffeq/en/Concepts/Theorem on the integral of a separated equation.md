---
id: separated-variables-integral-theorem
type: theorem
aliases: [Theorem 1.3.1]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=5]]", "[[Lec03-en#^s5]]", "[[Lec03.pdf#page=6]]", "[[Lec03-en#^s6]]"]
prereqs: ["[[Equation with separated variables]]", "[[Integral of an equation in symmetric form]]"]
used_in: []
status: verified
---
# Theorem on the integral of a separated equation

> [!theorem] Theorem 1.3.1
> (Under the assumptions: $G=(a,b)\times(\alpha,\beta)$, $m\in C(a,b)$, $n\in C(\alpha,\beta)$, $(x_0,y_0)\in G$, $m^2(x_0)+n^2(y_0)\neq0$, the equation $m(x)dx+n(y)dy=0$.)
>
> The expression
> $$
> U(x,y)=\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt
> $$
> is a smooth integral. ([[Lec03.pdf#page=5|L3, sl. 5]])

^thm

> [!proof]- Proof (board)
> $U(x,y)=\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt\in C^1(G)$, since $m,n\in C(G)$.
>
> Refresher: $\int f(t)dt=F(t)+C$ and $F'(t)=f(t)$; $\displaystyle\int_a^x f(t)dt=F(x)-F(a)$ $\Rightarrow$ $\dfrac{d}{dx}(F(x)-F(a))=F'(x)=f(x)$.
> $$
> \Rightarrow\ \begin{cases}\dfrac{\partial u}{\partial x}=m(x)\\[2mm] \dfrac{\partial u}{\partial y}=n(y)\end{cases}
> \Rightarrow\ \begin{vmatrix}\dfrac{\partial u}{\partial x}&\dfrac{\partial u}{\partial y}\\ m&n\end{vmatrix}=\begin{vmatrix}m&n\\ m&n\end{vmatrix}\equiv0;
> $$
> $$
> \left|\frac{\partial u}{\partial x}\right|+\left|\frac{\partial u}{\partial y}\right|=|m(x)|+|n(y)|\neq0,\ \text{since}\ m^2+n^2\neq0\ \text{by assumption}. \ ∎
> $$
> ([[Lec03.pdf#page=6|L3, sl. 6]])

^proof

Remark on the same board: $\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C$ is the general integral (see [[Equation with separated variables]]). ([[Lec03.pdf#page=6|L3, sl. 6]])
