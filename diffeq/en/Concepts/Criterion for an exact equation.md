---
id: exact-equation-criterion
type: theorem
aliases: [Theorem 1.3.3, condition dm/dy = dn/dx]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=10]]", "[[Lec03-en#^s10]]", "[[Lec03.pdf#page=11]]", "[[Lec03-en#^s11]]", "[[Lec03.pdf#page=12]]", "[[Lec03-en#^s12]]", "[[Lec03.pdf#page=13]]", "[[Lec03-en#^s13]]"]
prereqs: ["[[Exact equation]]"]
used_in: ["[[Solving an exact equation]]", "[[Theorem on existence of an integrating factor]]"]
status: verified
---
# Criterion for an exact equation

> [!theorem] Theorem 1.3.3
> Let $G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2$ and let $m,n\in C^1(G)$. Then
> $$
> m(x,y)dx+n(x,y)dy=0\ \text{is an exact equation}
> \quad\Updownarrow\quad
> \frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}\ \ \text{in}\ G.
> $$
> ([[Lec03.pdf#page=10|L3, sl. 10]])

^thm

> [!proof]- Proof (boards)
> **(N)** Our equation is an exact equation $\Rightarrow$ $\exists\,u\in C^1(G)$: $\dfrac{\partial u}{\partial x}=m$ and $\dfrac{\partial u}{\partial y}=n$;
> $$
> \frac{\partial m}{\partial y}=\frac{\partial}{\partial y}\Bigl(\frac{\partial u}{\partial x}\Bigr)=\frac{\partial^2u}{\partial x\partial y}\in C(G),\ \text{since}\ m\in C^1;\qquad
> \frac{\partial n}{\partial x}=\frac{\partial}{\partial x}\Bigl(\frac{\partial u}{\partial y}\Bigr)=\frac{\partial^2u}{\partial y\partial x}\in C(G),\ \text{since}\ n\in C^1
> $$
> $\Rightarrow$ $\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}$ ✓.
>
> **(S)** $\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}$ $\Rightarrow$ we have to construct $u$. First let $\dfrac{\partial u}{\partial x}=m$ hold:
> $$
> u(x,y)=\int_{x_0}^{x}m(s,y)ds+\varphi(y)\ \Rightarrow\ \frac{\partial u}{\partial y}(x,y)=\frac{\partial}{\partial y}\Bigl(\int_{x_0}^{x}m(s,y)ds\Bigr)+\varphi'(y)
> $$
> (figure: the rectangle $(a,b)\times(\alpha,\beta)$, the point $x_0$ and a horizontal segment at height $y$). ([[Lec03.pdf#page=11|L3, sl. 11]])
>
> Refresher: $\displaystyle\int_c^d f(x,\gamma)dx$, $f\in C$, $\dfrac{\partial f}{\partial\gamma}\in C$ $\Rightarrow$ $\dfrac{\partial}{\partial\gamma}\Bigl(\int_c^d f(x,\gamma)dx\Bigr)=\int_c^d\dfrac{\partial f}{\partial\gamma}(x,\gamma)dx$.
> $$
> \frac{\partial u}{\partial y}=\int_{x_0}^{x}\frac{\partial}{\partial y}m(s,y)ds+\varphi'(y)\overset{\frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}}{=}\int_{x_0}^{x}\frac{\partial n}{\partial x}(s,y)ds+\varphi'(y)=n(x,y)-n(x_0,y)+\varphi'(y).
> $$
> So we have obtained $\dfrac{\partial u}{\partial y}=n(x,y)-n(x_0,y)+\varphi'(y)$. We need $\dfrac{\partial u}{\partial y}=n(x,y)$
> $$
> \Rightarrow\ \varphi'(y)=n(x_0,y),\ y_0\in(\alpha,\beta)\ \Rightarrow\ \varphi(y)=\int_{y_0}^{y}n(x_0,t)dt
> $$
> $$
> \Rightarrow\ U(x,y)\equiv\int_{x_0}^{x}m(s,y)ds+\int_{y_0}^{y}n(x_0,t)dt,\qquad x_0\in(a,b),\ y_0\in(\alpha,\beta). \ ∎
> $$
> ([[Lec03.pdf#page=12|L3, sl. 12]])
>
> Had we started with a vertical line, we would get $U(x,y)=\displaystyle\int_{x_0}^{x}m(s,y_0)ds+\int_{y_0}^{y}n(x,t)dt$. ([[Lec03.pdf#page=13|L3, sl. 13]])

^proof
