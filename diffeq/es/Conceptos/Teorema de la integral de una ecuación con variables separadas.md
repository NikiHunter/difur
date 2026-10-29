---
id: separated-variables-integral-theorem
type: theorem
aliases: [teorema 1.3.1]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=5]]", "[[Lec03-es#^s5]]", "[[Lec03.pdf#page=6]]", "[[Lec03-es#^s6]]"]
prereqs: ["[[Ecuación con variables separadas]]", "[[Integral de una ecuación en forma simétrica]]"]
used_in: []
status: verified
---
# Teorema de la integral de una ecuación con variables separadas

> [!theorem] Teorema 1.3.1
> (Bajo las hipótesis: $G=(a,b)\times(\alpha,\beta)$, $m\in C(a,b)$, $n\in C(\alpha,\beta)$, $(x_0,y_0)\in G$, $m^2(x_0)+n^2(y_0)\neq0$, la ecuación $m(x)dx+n(y)dy=0$.)
>
> La expresión
> $$
> U(x,y)=\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt
> $$
> es una integral suave. ([[Lec03.pdf#page=5|L3, diap. 5]])

^thm

> [!proof]- Demostración (pizarra)
> $U(x,y)=\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt\in C^1(G)$, pues $m,n\in C(G)$.
>
> Recordatorio: $\int f(t)dt=F(t)+C$ y $F'(t)=f(t)$; $\displaystyle\int_a^x f(t)dt=F(x)-F(a)$ $\Rightarrow$ $\dfrac{d}{dx}(F(x)-F(a))=F'(x)=f(x)$.
> $$
> \Rightarrow\ \begin{cases}\dfrac{\partial u}{\partial x}=m(x)\\[2mm] \dfrac{\partial u}{\partial y}=n(y)\end{cases}
> \Rightarrow\ \begin{vmatrix}\dfrac{\partial u}{\partial x}&\dfrac{\partial u}{\partial y}\\ m&n\end{vmatrix}=\begin{vmatrix}m&n\\ m&n\end{vmatrix}\equiv0;
> $$
> $$
> \left|\frac{\partial u}{\partial x}\right|+\left|\frac{\partial u}{\partial y}\right|=|m(x)|+|n(y)|\neq0,\ \text{pues}\ m^2+n^2\neq0\ \text{por hipótesis}. \ ∎
> $$
> ([[Lec03.pdf#page=6|L3, diap. 6]])

^proof

Observación en la misma pizarra: $\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C$ es la integral general (véase [[Ecuación con variables separadas]]). ([[Lec03.pdf#page=6|L3, diap. 6]])
