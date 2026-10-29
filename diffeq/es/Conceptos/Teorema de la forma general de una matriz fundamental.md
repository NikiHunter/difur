---
id: fundamental-matrix-general-form
type: theorem
aliases: [teorema 4.2.5, "Φ(t)A"]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=20]]", "[[Lec15-es#^s20]]", "[[Lec15.pdf#page=21]]", "[[Lec15-es#^s21]]", "[[Lec15.pdf#page=22]]", "[[Lec15-es#^s22]]"]
prereqs: ["[[Matriz fundamental]]", "[[Teorema de la solución general de un sistema lineal homogéneo]]"]
used_in: ["[[Método de Euler para sistemas lineales]]"]
status: verified
---
# Teorema de la forma general de una matriz fundamental

> [!theorem] Teorema 4.2.5
> Sea $\Phi(t)$ una matriz fundamental. El conjunto de todas las matrices fundamentales coincide con el conjunto de las matrices de la forma
> $$
> \{\Phi(t)\mathbb{A}:\ \mathbb{A}\ \text{es una matriz constante de tamaño}\ (n\times n),\ \det\mathbb{A}\neq0\}.
> $$
> ([[Lec15.pdf#page=20|L15, diap. 20]])

^thm

> [!proof]- Demostración (pizarras)
> **①** Sea $\Phi_1(t)$ otra matriz fundamental, $\Phi_1(t)=(\varphi_1\ \varphi_2\ \dots\ \varphi_n)$ (las columnas $\Phi_1$ son soluciones del sistema). Por el [[Teorema de la solución general de un sistema lineal homogéneo|teorema 4.2.4]] $\exists\,c_1,\dots,c_n\in\mathbb{R}^n$ tales que $\varphi_1=\Phi c_1$, $\varphi_2=\Phi c_2$, …, $\varphi_n=\Phi c_n$. Pero entonces
> $$
> \Phi_1=(\Phi c_1\ \ \Phi c_2\ \dots\ \Phi c_n)=\Phi\cdot\tilde C,\qquad\underbrace{\det\Phi_1}_{\neq0}=\underbrace{\det\Phi}_{\neq0}\cdot\det\tilde C\ \Rightarrow\ \det\tilde C\neq0.
> $$
> ([[Lec15.pdf#page=21|L15, diap. 21]])
>
> $\Rightarrow$ obtenemos que toda matriz fundamental $\Phi_1$ puede escribirse como $\Phi_1=\Phi\cdot\tilde C$.
>
> **②** Recíprocamente: consideremos la matriz $\Phi(t)\cdot\mathbb{A}$, donde $\det\mathbb{A}\neq0$, $\mathbb{A}$ es una matriz constante $(n\times n)$ $\Rightarrow$ cada columna de $\Phi(t)\cdot\mathbb{A}$ es combinación lineal de soluciones;
> $$
> \det(\Phi\mathbb{A})=\underbrace{\det\Phi}_{\neq0}\cdot\underbrace{\det\mathbb{A}}_{\neq0}\ \Rightarrow\ \det(\Phi\mathbb{A})\neq0\ \Rightarrow\ \Phi\mathbb{A}\ \text{es una matriz fundamental.}\ ∎
> $$
> ([[Lec15.pdf#page=22|L15, diap. 22]])

^proof
