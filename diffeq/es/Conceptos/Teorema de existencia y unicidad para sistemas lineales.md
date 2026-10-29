---
id: linear-system-existence-uniqueness
type: theorem
aliases: [teorema 4.1.1, existencia y unicidad de soluciones de un sistema lineal]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=7]]", "[[Lec15-es#^s7]]"]
prereqs: ["[[Sistema lineal de EDO]]", "[[Dominio de unicidad]]", "[[Solución completa]]"]
used_in: ["[[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]]", "[[Teorema de existencia de una matriz fundamental]]", "[[Teorema de la solución general de un sistema lineal homogéneo]]"]
status: verified
---
# Teorema de existencia y unicidad para sistemas lineales

> [!theorem] Teorema 4.1.1
> Sea $\mathbb{P}(t),Q(t)\in C[a,b]$. Entonces
> 1. $\forall(t_0,x_0)\in(a,b)\times\mathbb{R}^n$ existe una solución del problema de Cauchy.
> 2. $G=(a,b)\times\mathbb{R}^n$ es un dominio de unicidad.
> 3. Toda solución completa está definida en $(a,b)$.
>
> ([[Lec15.pdf#page=7|L15, diap. 7]])

^thm

> [!theorem] Corolario
> Sean $\varphi_1$, $\varphi_2$ soluciones de un sistema lineal en $(a,b)$ y supongamos que existe $t_0\in(a,b)$ tal que $\varphi_1(t_0)=\varphi_2(t_0)$. Entonces $\varphi_1\equiv\varphi_2$ en $(a,b)$. ([[Lec15.pdf#page=7|L15, diap. 7]])

^cor

> [!gap] Las diapositivas no dan la demostración del teorema 4.1.1 ni de su corolario
> Solo se dan los enunciados.

> [!external] Complemento fuera del material de las clases
> Los puntos 1–2 suelen deducirse como en el [[Teorema de existencia y unicidad para EDL-n|teorema 3.1.1]]: $f(t,x)=\mathbb{P}(t)x+Q(t)$ es continua y $\frac{\partial f}{\partial x}=\mathbb{P}(t)$ es continua; después se aplican el [[Teorema de Picard|teorema de Picard]] y el [[Teorema de existencia y unicidad|teorema 2.5.2]]; el punto 3 requiere una estimación aparte del crecimiento de la solución (por ejemplo, mediante el [[Lema de Gronwall|lema de Gronwall]]).
> Estado: needs-check; esto no aparece en las diapositivas.
