---
id: symmetric-form-uniqueness
type: theorem
aliases: [teorema 1.2.3, corolario de la curva integral única]
tags: [ode/symmetric-form]
sources: ["[[Lec02.pdf#page=16]]", "[[Lec02-es#^s16]]", "[[Lec02.pdf#page=17]]", "[[Lec02-es#^s17]]", "[[Lec02.pdf#page=18]]", "[[Lec02-es#^s18]]"]
prereqs: ["[[Punto de unicidad de una ecuación en forma simétrica]]", "[[Teorema de unicidad para EDO de primer orden]]"]
used_in: []
status: verified
---
# Teorema de unicidad para ecuaciones en forma simétrica

> [!theorem] Teorema 1.2.3
> Sea $m,n\in C^1(G)$, sea $(x_0,y_0)\in G$ y sea
> $$
> m(x_0,y_0)\cdot n(x_0,y_0)\neq0.
> $$
> Entonces $(x_0,y_0)$ es un punto de unicidad de la ecuación (1.2.1). ([[Lec02.pdf#page=16|L2, diap. 16]])

^thm

Anotación manuscrita en la diapositiva (las condiciones del teorema de unicidad 1.1.2): $y'=f(x,y)$ $\Rightarrow$ $f\in C(G)$, $\dfrac{\partial f}{\partial y}\in C(G)$; la figura muestra dos curvas tangentes en el punto $(x_0,y_0)$. ([[Lec02.pdf#page=16|L2, diap. 16]])

> [!proof]- Demostración (pizarra)
> Primero nos ocupamos de la ecuación (1.2.2): $y'=-\dfrac{m(x,y)}{n(x,y)}$ $\Rightarrow$ $-\dfrac{m(x,y)}{n(x,y)}\in C^1(G)$ $=:f(x,y)$;
> $$
> \frac{\partial f}{\partial y}=-\frac{\partial}{\partial y}\left(\frac{m(x,y)}{n(x,y)}\right)=-\frac{m_y\cdot n-m\cdot n_y}{n^2}\in C(U(x_0,y_0)),
> $$
> en la que $m(x,y)\cdot n(x,y)\neq0$.
>
> $\Rightarrow$ por el teorema de unicidad para una ED de primer orden resuelta respecto a la derivada, $\Rightarrow$ $(x^0,y^0)$ es un punto de unicidad de (1.2.2).
>
> El caso (1.2.3) se trata de manera análoga. ∎ ([[Lec02.pdf#page=17|L2, diap. 17]])

^proof

> [!theorem] Corolario
> Sea $m,n\in C^1(G)$, sea $(x_0,y_0)\in G$ y sea $m(x_0,y_0)\cdot n(x_0,y_0)\neq0$.
>
> Entonces por el punto $(x_0,y_0)$ pasa una única curva integral. ([[Lec02.pdf#page=18|L2, diap. 18]])

^cor
