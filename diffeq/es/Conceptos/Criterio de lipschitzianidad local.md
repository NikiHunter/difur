---
id: local-lipschitz-criterion
type: theorem
aliases: [teorema 2.3.1, criterio de lipschitzianidad (local) para funciones]
tags: [ode/lipschitz]
sources: ["[[Lec07.pdf#page=7]]", "[[Lec07-es#^s7]]", "[[Lec07.pdf#page=8]]", "[[Lec07-es#^s8]]", "[[Lec07.pdf#page=9]]", "[[Lec07-es#^s9]]", "[[Lec07.pdf#page=10]]", "[[Lec07-es#^s10]]"]
prereqs: ["[[Condición de Lipschitz local]]", "[[Matriz jacobiana]]", "[[Norma matricial]]"]
used_in: ["[[Teorema de existencia y unicidad]]"]
status: verified
---
# Criterio de lipschitzianidad local

> [!theorem] Teorema 2.3.1
> Sean $G\subset\mathbb{R}^{m+1}_{t,x}$, $f:G\to\mathbb{R}^m$. Entonces
> $$
> \frac{\partial f}{\partial x}\in C(G)\ \Rightarrow\ f\in\mathrm{Lip}_{x,loc}(G).
> $$
> ([[Lec07.pdf#page=7|L7, diap. 7]])

^thm

> [!theorem] Corolario
> Sea $G$ convexo y sea $\bigl\|\frac{\partial f}{\partial x}\bigr\|\leqslant M$ en $G$. Entonces $f\in\mathrm{Lip}_x(G)$ con constante de Lipschitz $L=mM$. ([[Lec07.pdf#page=7|L7, diap. 7]])

^cor

> [!warning] ⟦S-L07P07⟧ El «criterio» de la diapositiva es solo una condición suficiente
> La diapositiva se titula «Criterio de lipschitzianidad (local) para funciones», pero el teorema 2.3.1 afirma solo la implicación «$\Rightarrow$»; el recíproco no está en las diapositivas. ([[Lec07.pdf#page=7|L7, diap. 7]])

> [!proof]- Demostración (pizarras)
> Tomemos $(t_0,x_0)\in G$, $\overline U\subset G$ (figura: un entorno $U$ del punto $(t_0,x_0)$ en $G$).
> $$
> \frac{\partial f}{\partial x}\in C(G)\ \Rightarrow\ \Bigl\|\frac{\partial f}{\partial x}\Bigr\|\le M\ \text{en}\ \overline U\ \Rightarrow\ \Bigl|\frac{\partial f_i}{\partial x_j}(t,x)\Bigr|\le M\quad\forall(t,x)\in\overline U.
> $$
> Mostremos que $U$ puede tomarse como el entorno buscado y $L=n\cdot M$ (en las pizarras la dimensión se denota $n$). ([[Lec07.pdf#page=8|L7, diap. 8]])
>
> Consideremos $(t,\bar x)$ y $(t,\bar{\bar x})\in U$. Comprobemos que $|f(t,\bar x)-f(t,\bar{\bar x})|\le nM|\bar x-\bar{\bar x}|$, es decir, mostremos que $\forall i=1,\dots,n$: $|f_i(t,\bar x)-f_i(t,\bar{\bar x})|\le nM|\bar x-\bar{\bar x}|$.
>
> Consideremos la función escalar del argumento escalar $s$: $g(s):=f_i(t,\bar x+s(\bar{\bar x}-\bar x))$, $s\in[0,1]$. Es claro que $g(0)=f_i(t,\bar x)$, $g(1)=f_i(t,\bar{\bar x})$. ([[Lec07.pdf#page=9|L7, diap. 9]])
> $$
> |f_i(t,\bar x)-f_i(t,\bar{\bar x})|=|g(0)-g(1)|=|g(1)-g(0)|\overset{\text{fórmula de Lagrange}}{=}|g'(\theta)(1-0)|=|g'(\theta)|;
> $$
> $$
> g(s)=f_i\Bigl(t,\begin{pmatrix}\bar x_1\\ \vdots\\ \bar x_m\end{pmatrix}+s\begin{pmatrix}\bar{\bar x}_1-\bar x_1\\ \vdots\\ \bar{\bar x}_m-\bar x_m\end{pmatrix}\Bigr),\qquad
> g'(s)=\sum_{j=1}^{n}\frac{\partial f_i}{\partial x_j}(\bar{\bar x}_j-\bar x_j)
> $$
> $$
> \Rightarrow\ |g'(s)|\le n\cdot M|\bar{\bar x}-\bar x|\ \Rightarrow\ |g(1)-g(0)|\le nM|\bar{\bar x}-\bar x|.\ ∎
> $$
> ([[Lec07.pdf#page=10|L7, diap. 10]])

^proof

![[Lec07_с08_область_U.png]]
