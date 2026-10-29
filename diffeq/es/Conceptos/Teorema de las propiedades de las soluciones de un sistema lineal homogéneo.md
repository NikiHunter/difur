---
id: homogeneous-system-wronskian-theorem
type: theorem
aliases: [teorema 4.2.2, corolario del teorema 4.2.2, dependencia lineal de las soluciones de un sistema]
tags: [ode/linear-systems]
sources: ["[[Lec12.pdf#page=12]]", "[[Lec12-es#^s12]]", "[[Lec15.pdf#page=7]]", "[[Lec15-es#^s7]]", "[[Lec15.pdf#page=11]]", "[[Lec15-es#^s11]]", "[[Lec15.pdf#page=13]]", "[[Lec15-es#^s13]]", "[[Lec15.pdf#page=14]]", "[[Lec15-es#^s14]]", "[[Lec15.pdf#page=15]]", "[[Lec15-es#^s15]]"]
prereqs: ["[[Determinante de soluciones de un sistema lineal homogéneo]]", "[[Dependencia lineal de funciones vectoriales]]", "[[Teorema de existencia y unicidad para sistemas lineales]]", "[[Teorema del conjunto de soluciones de un sistema lineal homogéneo]]"]
used_in: ["[[Método de Lagrange para sistemas lineales]]", "[[Método de Euler para sistemas lineales]]", "[[Teorema de existencia de una matriz fundamental]]", "[[Teorema de la solución general de un sistema lineal homogéneo]]"]
status: verified
---
# Teorema de las propiedades de las soluciones de un sistema lineal homogéneo

> [!theorem] Teorema 4.2.2
> Los tres enunciados siguientes son equivalentes.
> 1. $x_1(t),\dots,x_n(t)$ son linealmente dependientes en $(a,b)$;
> 2. $W(t)\equiv0$ $\forall t\in(a,b)$;
> 3. $\exists\,t_0\in(a,b)$ tal que $W(t_0)=0$.
>
> ([[Lec15.pdf#page=11|L15, diap. 11]])

^thm

> [!theorem] Corolario
> Los tres enunciados siguientes son equivalentes.
> 1. $x_1(t),\dots,x_n(t)$ son linealmente independientes en $(a,b)$;
> 2. $W(t)\neq0$ $\forall t\in(a,b)$;
> 3. $\exists\,t_0\in(a,b)$ tal que $W(t_0)\neq0$.
>
> ([[Lec15.pdf#page=15|L15, diap. 15]])

^cor

> [!proof]- Demostración (pizarras): ① ⇒ ② ⇒ ③ ⇒ ①, «② ⇒ ③ es evidente»
> Denotemos por $X(t)=(x_1(t)\ \dots\ x_n(t))$ la matriz de columnas $x_i(t)$ (en la pizarra se denota $x(t)$ y se escribe como una columna — ⟦A-L15P13⟧).
>
> **① ⇒ ②.** $x_1(t),\dots,x_n(t)$ son linealmente dependientes $\Rightarrow$ $\exists\,C_1,\dots,C_n$: $|C_1|+\dots+|C_n|\neq0$,
> $$
> c_1x_1(t)+\dots+c_nx_n(t)=0\ \Updownarrow\ X(t)\cdot C=0,\quad C=\begin{pmatrix}c_1\\ \vdots\\ c_n\end{pmatrix}\ \Rightarrow\ \det X(t)=W(t)=0.
> $$
> **③ ⇒ ①.** $\exists\,t_0\in(a,b)$: $W(t_0)=0$ $\Downarrow$ ([[Lec15.pdf#page=13|L15, diap. 13]]) consideremos $X(t_0)\cdot C=0$, $C\in\mathbb{R}^n$:
> $$
> \det X(t_0)=W(t_0)=0\ \Rightarrow\ \exists\,C^*=\begin{pmatrix}c_1^*\\ \vdots\\ c_n^*\end{pmatrix}\neq0:\ X(t_0)\cdot C^*=0.
> $$
> ¡Pero! $X(t_0)\cdot C^*=c_1^*x_1(t_0)+c_2^*x_2(t_0)+\dots+c_n^*x_n(t_0)=0$, $C^*\neq0$.
>
> *Paso omitido en la pizarra* ⟦M-L15P14⟧: $y(t):=c_1^*x_1(t)+\dots+c_n^*x_n(t)$ es solución del sistema homogéneo ([[Teorema del conjunto de soluciones de un sistema lineal homogéneo|teorema 4.2.1]]), y $y(t_0)=0$; la función nula también es solución con el mismo valor en $t_0$; por el corolario del [[Teorema de existencia y unicidad para sistemas lineales|teorema 4.1.1]] $y(t)\equiv0$ en $(a,b)$.
>
> $\Rightarrow$ $x_1(t),x_2(t),\dots,x_n(t)$ son linealmente dependientes. ∎ ([[Lec15.pdf#page=14|L15, diap. 14]], [[Lec15.pdf#page=7|diap. 7]])

^proof

> [!warning] ⟦A-L15P13⟧ La matriz se denota como un vector columna (corrección aceptada, marcada)
> En las pizarras 13–14 la matriz de columnas $x_1(t),\dots,x_n(t)$ se escribe con la misma letra $x(t)$ y como una columna $(x_1,\dots,x_n)^T$; como se toma $\det x(t)=W(t)$, es una matriz $(x_1(t)\ \dots\ x_n(t))$. Arriba se denota $X(t)$. ([[Lec15.pdf#page=13|L15, diap. 13]])

> [!warning] ⟦M-L15P14⟧ Falta el paso «igualdad en un punto ⇒ identidad» (corrección aceptada, marcada)
> En la pizarra la dependencia lineal en $(a,b)$ se deduce directamente de $c_1^*x_1(t_0)+\dots+c_n^*x_n(t_0)=0$. El paso que falta aparece arriba en cursiva y se apoya solo en enunciados de las diapositivas (el teorema 4.2.1 y el corolario del teorema 4.1.1); la demostración para ecuaciones de orden $n$ está organizada igual ([[Lec12.pdf#page=12|L12, diap. 12]]). ([[Lec15.pdf#page=14|L15, diap. 14]])
