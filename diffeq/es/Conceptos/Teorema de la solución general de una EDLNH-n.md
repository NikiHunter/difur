---
id: inhomogeneous-general-solution
type: theorem
aliases: [teorema 3.4.1, solución general de una ecuación no homogénea de orden n]
tags: [ode/linear-inhomogeneous]
sources: ["[[Lec14.pdf#page=5]]", "[[Lec14-es#^s5]]", "[[Lec14.pdf#page=6]]", "[[Lec14-es#^s6]]"]
prereqs: ["[[Ecuación lineal no homogénea de orden n]]", "[[Teorema de la solución general de una EDLH-n]]"]
used_in: ["[[Método de Lagrange]]"]
status: verified
---
# Teorema de la solución general de una EDLNH-n

> [!theorem] Teorema 3.4.1
> Sea $y_1,\dots,y_n$ un SFS de la ecuación lineal homogénea (3.4.2), y sea $\psi(t)$ una solución particular de la ecuación (3.4.1).
>
> Entonces para toda solución $x(t)$ de la ecuación (3.4.1) existe un único conjunto de constantes $c_1,\dots,c_n$ tal que
> $$
> x(t)=\psi(t)+c_1y_1(t)+\dots+c_ny_n(t).
> $$
> ([[Lec14.pdf#page=5|L14, diap. 5]])

^thm

> [!proof]- Demostración (pizarra)
> $\psi$ es una solución particular, es decir,
> $$
> \psi^{(n)}+p_1\psi^{(n-1)}+\dots+p_n\psi=q\qquad(*)
> $$
> Consideremos otra solución $x=x(t)$:
> $$
> x^{(n)}+p_1x^{(n-1)}+\dots+p_nx=q\qquad(**)
> $$
> $$
> (**)-(*)=(x-\psi)^{(n)}+p_1(x-\psi)^{(n-1)}+\dots+p_n(x-\psi)=0
> $$
> $\Rightarrow$ $(x-\psi)$ es solución de la ecuación homogénea (3.4.2). Por el [[Teorema de la solución general de una EDLH-n|teorema sobre la solución general de una EDLH-$n$]] $\Rightarrow$ $\exists$ un único conjunto $c_1,c_2,\dots,c_n$:
> $$
> x-\psi\equiv c_1y_1+c_2y_2+\dots+c_ny_n.\ ∎
> $$
> ([[Lec14.pdf#page=6|L14, diap. 6]])

^proof
