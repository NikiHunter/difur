---
id: symmetric-form-existence
type: theorem
aliases: [teorema 1.2.1]
tags: [ode/symmetric-form]
sources: ["[[Lec02.pdf#page=10]]", "[[Lec02-es#^s10]]", "[[Lec02.pdf#page=11]]", "[[Lec02-es#^s11]]"]
prereqs: ["[[Problema de Cauchy para una ecuación en forma simétrica]]", "[[Punto singular de una ecuación en forma simétrica]]", "[[Teorema de Peano]]"]
used_in: []
status: verified
---
# Teorema de existencia para ecuaciones en forma simétrica

> [!theorem] Teorema 1.2.1
> Sea el punto $(x_0,y_0)\in G$ un punto no singular de la ecuación (1.2.1) y sea $m,n\in C(G)$.
> $$
> \Downarrow
> $$
> Existe una solución del problema de Cauchy con datos iniciales $(x_0,y_0)$. ([[Lec02.pdf#page=10|L2, diap. 10]])

^thm

> [!proof]- Demostración (pizarra)
> Supongamos (para fijar ideas) que $n(x_0,y_0)\neq0$.
>
> $n\in C(G)$, $n(x_0,y_0)\neq0$ $\Rightarrow$ por el teorema de conservación del signo de una función continua podemos afirmar que $\exists\,U(x_0,y_0)\subset G$: $n(x,y)\neq0$ $\forall(x,y)\in U(x_0,y_0)$.
>
> Además, $y'=\dfrac{dy}{dx}=-\dfrac{m(x,y)}{n(x,y)}=:f(x,y)$; $f(x,y)$ está definida en $U(x_0,y_0)$ y es continua en $U(x_0,y_0)$, pues $m,n\in C(G)$ y $n\neq0$.
>
> $\Rightarrow$ por el [[Teorema de Peano|teorema de Peano]] $\Rightarrow$ $\exists$ una solución $y=y(x)$ en algún intervalo $(a,b)\ni x_0$: $y(x_0)=y_0$. ∎ ([[Lec02.pdf#page=11|L2, diap. 11]])

^proof

![[Lec02_с11_окрестность.png]]
