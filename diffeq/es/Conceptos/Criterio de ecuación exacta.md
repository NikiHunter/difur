---
id: exact-equation-criterion
type: theorem
aliases: [teorema 1.3.3, condición dm/dy = dn/dx]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=10]]", "[[Lec03-es#^s10]]", "[[Lec03.pdf#page=11]]", "[[Lec03-es#^s11]]", "[[Lec03.pdf#page=12]]", "[[Lec03-es#^s12]]", "[[Lec03.pdf#page=13]]", "[[Lec03-es#^s13]]"]
prereqs: ["[[Ecuación exacta]]"]
used_in: ["[[Resolución de la ecuación exacta]]", "[[Teorema de existencia de un factor integrante]]"]
status: verified
---
# Criterio de ecuación exacta

> [!theorem] Teorema 1.3.3
> Sea $G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2$ y sea $m,n\in C^1(G)$. Entonces
> $$
> m(x,y)dx+n(x,y)dy=0\ \text{es una ecuación exacta}
> \quad\Updownarrow\quad
> \frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}\ \ \text{en}\ G.
> $$
> ([[Lec03.pdf#page=10|L3, diap. 10]])

^thm

> [!proof]- Demostración (pizarras)
> **(N)** Nuestra ecuación es una ecuación exacta $\Rightarrow$ $\exists\,u\in C^1(G)$: $\dfrac{\partial u}{\partial x}=m$ y $\dfrac{\partial u}{\partial y}=n$;
> $$
> \frac{\partial m}{\partial y}=\frac{\partial}{\partial y}\Bigl(\frac{\partial u}{\partial x}\Bigr)=\frac{\partial^2u}{\partial x\partial y}\in C(G),\ \text{pues}\ m\in C^1;\qquad
> \frac{\partial n}{\partial x}=\frac{\partial}{\partial x}\Bigl(\frac{\partial u}{\partial y}\Bigr)=\frac{\partial^2u}{\partial y\partial x}\in C(G),\ \text{pues}\ n\in C^1
> $$
> $\Rightarrow$ $\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}$ ✓.
>
> **(S)** $\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}$ $\Rightarrow$ hay que construir $u$. Supongamos primero que se cumple $\dfrac{\partial u}{\partial x}=m$:
> $$
> u(x,y)=\int_{x_0}^{x}m(s,y)ds+\varphi(y)\ \Rightarrow\ \frac{\partial u}{\partial y}(x,y)=\frac{\partial}{\partial y}\Bigl(\int_{x_0}^{x}m(s,y)ds\Bigr)+\varphi'(y)
> $$
> (figura: el rectángulo $(a,b)\times(\alpha,\beta)$, el punto $x_0$ y un segmento horizontal a la altura $y$). ([[Lec03.pdf#page=11|L3, diap. 11]])
>
> Recordatorio: $\displaystyle\int_c^d f(x,\gamma)dx$, $f\in C$, $\dfrac{\partial f}{\partial\gamma}\in C$ $\Rightarrow$ $\dfrac{\partial}{\partial\gamma}\Bigl(\int_c^d f(x,\gamma)dx\Bigr)=\int_c^d\dfrac{\partial f}{\partial\gamma}(x,\gamma)dx$.
> $$
> \frac{\partial u}{\partial y}=\int_{x_0}^{x}\frac{\partial}{\partial y}m(s,y)ds+\varphi'(y)\overset{\frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}}{=}\int_{x_0}^{x}\frac{\partial n}{\partial x}(s,y)ds+\varphi'(y)=n(x,y)-n(x_0,y)+\varphi'(y).
> $$
> Así hemos obtenido que $\dfrac{\partial u}{\partial y}=n(x,y)-n(x_0,y)+\varphi'(y)$. Necesitamos que $\dfrac{\partial u}{\partial y}=n(x,y)$
> $$
> \Rightarrow\ \varphi'(y)=n(x_0,y),\ y_0\in(\alpha,\beta)\ \Rightarrow\ \varphi(y)=\int_{y_0}^{y}n(x_0,t)dt
> $$
> $$
> \Rightarrow\ U(x,y)\equiv\int_{x_0}^{x}m(s,y)ds+\int_{y_0}^{y}n(x_0,t)dt,\qquad x_0\in(a,b),\ y_0\in(\alpha,\beta). \ ∎
> $$
> ([[Lec03.pdf#page=12|L3, diap. 12]])
>
> Si hubiéramos empezado por una recta vertical, obtendríamos $U(x,y)=\displaystyle\int_{x_0}^{x}m(s,y_0)ds+\int_{y_0}^{y}n(x,t)dt$. ([[Lec03.pdf#page=13|L3, diap. 13]])

^proof
