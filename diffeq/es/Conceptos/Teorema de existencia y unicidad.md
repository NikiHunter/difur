---
id: existence-uniqueness-theorem
type: theorem
aliases: [teorema 2.5.2]
tags: [ode/uniqueness]
sources: ["[[Lec10.pdf#page=8]]", "[[Lec10-es#^s8]]"]
prereqs: ["[[Teorema de Picard]]", "[[Teorema de unicidad]]", "[[Criterio de lipschitzianidad local]]"]
used_in: ["[[Teorema de existencia y unicidad para EDL-n]]"]
status: verified
---
# Teorema de existencia y unicidad

> [!theorem] Teorema 2.5.2
> Sea dado un sistema normal
> $$
> \frac{dx}{dt}=f(t,x),\qquad G\subset\mathbb{R}^{n+1}_{t,x}
> $$
> tal que $f\in C(G)$ y $\dfrac{\partial f}{\partial x}\in C(G)$.
>
> Entonces para $\forall(t_0,x_0)\in G$ existe una solución del problema de Cauchy con datos iniciales $(t_0,x_0)$, y $G$ es un dominio de unicidad. ([[Lec10.pdf#page=8|L10, diap. 8]])

^thm

> [!gap] Las diapositivas no dan la demostración del teorema 2.5.2
> Solo se da el enunciado.

> [!external] Complemento fuera del material de las clases
> El teorema suele deducirse así: de $\frac{\partial f}{\partial x}\in C(G)$, por el [[Criterio de lipschitzianidad local|teorema 2.3.1]], se sigue $f\in\mathrm{Lip}_{x,loc}(G)$; después el [[Teorema de Picard|teorema de Picard]] da la existencia y el [[Teorema de unicidad|teorema 2.5.1]], la unicidad.
> Estado: needs-check; esto no aparece en las diapositivas.
