---
id: wronskian-theorem
type: theorem
aliases: [teorema 3.2.2, corolario 3.2.2, teorema sobre la dependencia lineal de soluciones de una EDLH-n]
tags: [ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=8]]", "[[Lec12-es#^s8]]", "[[Lec12.pdf#page=9]]", "[[Lec12-es#^s9]]", "[[Lec12.pdf#page=10]]", "[[Lec12-es#^s10]]", "[[Lec12.pdf#page=11]]", "[[Lec12-es#^s11]]", "[[Lec12.pdf#page=12]]", "[[Lec12-es#^s12]]"]
prereqs: ["[[Wronskiano]]", "[[Dependencia lineal de funciones]]", "[[Teorema de existencia y unicidad para EDL-n]]", "[[Teorema de la linealidad del operador L]]"]
used_in: ["[[Sistema fundamental real de soluciones]]", "[[Teorema de existencia de un sistema fundamental]]", "[[Teorema de la solución general de una EDLH-n]]"]
status: verified
---
# Teorema de las propiedades del wronskiano

> [!theorem] Teorema 3.2.2
> Los tres enunciados siguientes son equivalentes:
> 1. $x_1(t),\dots,x_n(t)$ son linealmente dependientes $(a,b)$.
> 2. $\mathcal{W}(t)\equiv0$ $\forall t\in(a,b)$.
> 3. $\exists\,t_0\in(a,b)$: $\mathcal{W}(t_0)=0$.
>
> ([[Lec12.pdf#page=8|L12, diap. 8]])

^thm

> [!theorem] Corolario 3.2.2
> Los tres enunciados siguientes son equivalentes:
> 1. $x_1(t),\dots,x_n(t)$ son linealmente independientes $(a,b)$.
> 2. $\exists\,t_0\in(a,b)$: $\mathcal{W}(t_0)\neq0$.
> 3. $\mathcal{W}(t)\neq0$ $\forall t\in(a,b)$.
>
> ([[Lec12.pdf#page=8|L12, diap. 8]])

^cor

> [!proof]- Demostración (pizarras): ① ⇒ ② ⇒ ③ ⇒ ①, «② ⇒ ③ es evidente»
> **① ⇒ ②.** $x_1(t),\dots,x_n(t)$ son linealmente dependientes en $(a,b)$ $\Rightarrow$ $\exists\,C_1,\dots,C_n\in\mathbb{R}$ tales que $|C_1|+\dots+|C_n|\neq0$ y
> $$
> (*)\quad\begin{cases}C_1x_1(t)+C_2x_2(t)+\dots+C_nx_n(t)=0\quad\forall t\in(a,b)\\ C_1x_1'(t)+C_2x_2'(t)+\dots+C_nx_n'(t)=0\\ \dots\dots\dots\\ C_1x_1^{(n-1)}(t)+\dots+C_nx_n^{(n-1)}(t)=0\end{cases}
> $$
> ([[Lec12.pdf#page=9|L12, diap. 9]])
>
> Consideremos el sistema $(*)$ como un sistema de ecuaciones algebraicas lineales homogéneas con incógnitas $C_1,\dots,C_n$. Sabemos: $C_1,\dots,C_n$ existen y a la vez $\neq0$ (pues $|C_1|+\dots+|C_n|\neq0$ ⟦T-L12P10⟧) $\Rightarrow$ el determinante de la matriz de los coeficientes de $C_1,\dots,C_n$ es igual a $0$ $\Rightarrow$ $\mathcal{W}(t)=0$ $\forall t\in(a,b)$.
>
> **③ ⇒ ①.** Consideremos el sistema algebraico
> $$
> (**)\quad\begin{cases}C_1x_1(t_0)+\dots+C_nx_n(t_0)=0\\ C_1x_1'(t_0)+\dots+C_nx_n'(t_0)=0\\ \dots\dots\dots\\ C_1x_1^{(n-1)}(t_0)+\dots+C_nx_n^{(n-1)}(t_0)=0\end{cases}
> $$
> ([[Lec12.pdf#page=10|L12, diap. 10]])
>
> Se sabe que $\mathcal{W}(t_0)=0$ $\Rightarrow$ $\exists\,\tilde C_1,\dots,\tilde C_n$: $|\tilde C_1|+\dots+|\tilde C_n|\neq0$, que forman una solución del sistema $(**)$. Consideremos $x(t)=\tilde C_1x_1(t)+\dots+\tilde C_nx_n(t)$:
> 1. $x(t)$ es solución de la EDLH-$n$;
> 2. $x(t_0)=\tilde C_1x_1(t_0)+\dots+\tilde C_nx_n(t_0)=0$ según ③, $x'(t_0)=0$, …, $x^{(n-1)}(t_0)=0$.
>
> Pero, por otro lado, $x^*(t)\equiv0$ es solución de la EDLH-$n$. Comparemos $x(t)$ y $x^*(t)$. ([[Lec12.pdf#page=11|L12, diap. 11]])
>
> Observemos que $x^*(t_0)=0$, $(x^*)'(t_0)=0$, …, $(x^*)^{(n-1)}(t_0)=0$ $\Rightarrow$ por el teorema de unicidad del problema de Cauchy con datos iniciales $(t_0,0,\dots,0)$ $\Rightarrow$ $x(t)\equiv x^*(t)=0$ $\Rightarrow$ $\tilde C_1x_1(t)+\dots+\tilde C_nx_n(t)\equiv0$ en $(a,b)$, $|\tilde C_1|+\dots+|\tilde C_n|\neq0$ $\Rightarrow$ $x_1(t),\dots,x_n(t)$ son linealmente dependientes. ∎
>
> **El corolario 3.2.2** se sigue de que las negaciones de enunciados equivalentes también son equivalentes. ∎ ([[Lec12.pdf#page=12|L12, diap. 12]])

^proof

> [!warning] ⟦T-L12P10⟧ «$\geq0$» en lugar de «$\neq0$» (corrección aceptada, marcada)
> En el paréntesis de la pizarra: «pues $|C_1|+\dots+|C_n|\geq0$»; en la pizarra anterior la misma condición está escrita como $\neq0$ ([[Lec12.pdf#page=9|L12, diap. 9]]) — arriba se escribe $\neq0$. ([[Lec12.pdf#page=10|L12, diap. 10]])
