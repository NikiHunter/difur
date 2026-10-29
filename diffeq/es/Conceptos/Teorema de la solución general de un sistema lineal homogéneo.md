---
id: homogeneous-system-general-solution
type: theorem
aliases: [teorema 4.2.4, "x(t) = Φ(t)c"]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=18]]", "[[Lec15-es#^s18]]", "[[Lec15.pdf#page=19]]", "[[Lec15-es#^s19]]"]
prereqs: ["[[Matriz fundamental]]", "[[Teorema de existencia y unicidad para sistemas lineales]]", "[[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]]"]
used_in: ["[[Teorema de la forma general de una matriz fundamental]]", "[[Teorema de la solución general de un sistema lineal no homogéneo]]"]
status: verified
---
# Teorema de la solución general de un sistema lineal homogéneo

> [!theorem] Teorema 4.2.4
> Sea $\Phi(t)$ una matriz fundamental. Para toda solución $x(t)$ del sistema lineal homogéneo $\exists$ un único vector $c\in\mathbb{R}^n$ tal que
> $$
> x(t)=\Phi(t)\cdot c.
> $$
> ([[Lec15.pdf#page=18|L15, diap. 18]])

^thm

> [!proof]- Demostración (pizarra)
> Sea $x(t)$ una solución del sistema lineal homogéneo y sea $t_0\in(a,b)$. Consideremos el sistema algebraico lineal $\Phi(t_0)\cdot C=x(t_0)$. $\det\Phi(t_0)=W(t_0)\neq0$ $\Rightarrow$ $\exists!$ una solución $C^*\in\mathbb{R}^n$: $\Phi(t_0)\cdot C^*=x(t_0)$. Consideremos $\varphi(t)=\Phi(t)\cdot C^*$:
> $$
> \left.\begin{array}{l}\varphi(t_0)=\Phi(t_0)\cdot C^*=x(t_0)\\ \varphi(t)\ \text{es solución del sistema lineal homogéneo}\end{array}\right\}\Rightarrow\ \text{por la unicidad}\ \varphi(t)\equiv x(t)\ \forall t.\ ∎
> $$
> ([[Lec15.pdf#page=19|L15, diap. 19]])

^proof
