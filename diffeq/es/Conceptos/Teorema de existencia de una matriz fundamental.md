---
id: fundamental-matrix-existence
type: theorem
aliases: [teorema 4.2.3, existencia de una matriz fundamental]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=16]]", "[[Lec15-es#^s16]]", "[[Lec15.pdf#page=17]]", "[[Lec15-es#^s17]]"]
prereqs: ["[[Matriz fundamental]]", "[[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]]", "[[Teorema de existencia y unicidad para sistemas lineales]]"]
used_in: []
status: verified
---
# Teorema de existencia de una matriz fundamental

> [!theorem] Teorema 4.2.3
> Existe una matriz fundamental. ([[Lec15.pdf#page=16|L15, diap. 16]])

^thm

> [!proof]- Demostración (pizarra)
> Consideremos $e_i=(0,\dots,1,\dots,0)^T$ (el uno en la posición $i$), $1\le i\le n$; fijemos $t_0\in(a,b)$. Por el teorema de existencia de solución del problema de Cauchy con datos iniciales $(t_0,e_i)$ $\Rightarrow$ $\exists\,x_i(t)$: $x_i(t_0)=e_i$. Formemos la matriz $\Phi(t)=(x_1(t)\ x_2(t)\ \dots\ x_n(t))$:
> $$
> \det\Phi(t_0)=W(t_0)=\det(e_1\ e_2\ \dots\ e_n)=\det E=1\neq0
> $$
> $\Rightarrow$ $x_1(t),\dots,x_n(t)$ son linealmente independientes $\Rightarrow$ $\Phi(t)$ es una matriz fundamental. ∎ ([[Lec15.pdf#page=17|L15, diap. 17]])

^proof
