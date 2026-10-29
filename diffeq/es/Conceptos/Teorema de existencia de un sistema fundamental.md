---
id: fundamental-system-existence
type: theorem
aliases: [teorema 3.2.3]
tags: [ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=13]]", "[[Lec12-es#^s13]]", "[[Lec12.pdf#page=14]]", "[[Lec12-es#^s14]]"]
prereqs: ["[[Sistema fundamental de soluciones]]", "[[Teorema de las propiedades del wronskiano]]", "[[Teorema de existencia y unicidad para EDL-n]]"]
used_in: []
status: verified
---
# Teorema de existencia de un sistema fundamental

> [!theorem] Teorema 3.2.3
> Toda EDLH-$n$ tiene un sistema fundamental de soluciones. ([[Lec12.pdf#page=13|L12, diap. 13]])

^thm

> [!proof]- Demostración (pizarra)
> Consideremos una EDLH-$n$ arbitraria en $(a,b)$. Planteamos para esta ecuación los siguientes problemas de Cauchy (en el punto $t_0\in(a,b)$):
>
> | Problema de Cauchy 1 | Problema de Cauchy 2 | … | Problema de Cauchy $n$ |
> |---|---|---|---|
> | $x_0=1$, $x_0'=0$, …, $x_0^{(n-1)}=0$ | $x_0=0$, $x_0'=1$, …, $x_0^{(n-1)}=0$ | … | $x_0=0$, $x_0'=0$, …, $x_0^{(n-1)}=1$ |
> | $\Downarrow$ $\exists\,\varphi_1(t)$ es solución del problema de Cauchy | $\Downarrow$ $\exists\,\varphi_2(t)$ | … | $\Downarrow$ $\exists\,\varphi_n(t)$ |
>
> $$
> \mathcal{W}(t_0)=\begin{vmatrix}1&0&\dots&0\\ 0&1&&0\\ \vdots&0&\ddots&\\ 0&0&&1\end{vmatrix}=1\neq0\ \Rightarrow\ \varphi_1,\varphi_2,\dots,\varphi_n\ \text{son linealmente independientes}\ \Rightarrow\ \text{SFS}.\ ∎
> $$
> ([[Lec12.pdf#page=14|L12, diap. 14]])

^proof
