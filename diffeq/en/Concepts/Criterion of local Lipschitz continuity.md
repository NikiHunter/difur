---
id: local-lipschitz-criterion
type: theorem
aliases: [Theorem 2.3.1, criterion of (local) Lipschitz continuity for functions]
tags: [ode/lipschitz]
sources: ["[[Lec07.pdf#page=7]]", "[[Lec07-en#^s7]]", "[[Lec07.pdf#page=8]]", "[[Lec07-en#^s8]]", "[[Lec07.pdf#page=9]]", "[[Lec07-en#^s9]]", "[[Lec07.pdf#page=10]]", "[[Lec07-en#^s10]]"]
prereqs: ["[[Local Lipschitz condition]]", "[[Jacobian matrix]]", "[[Matrix norm]]"]
used_in: ["[[Existence and uniqueness theorem]]"]
status: verified
---
# Criterion of local Lipschitz continuity

> [!theorem] Theorem 2.3.1
> Let $G\subset\mathbb{R}^{m+1}_{t,x}$, $f:G\to\mathbb{R}^m$. Then
> $$
> \frac{\partial f}{\partial x}\in C(G)\ \Rightarrow\ f\in\mathrm{Lip}_{x,loc}(G).
> $$
> ([[Lec07.pdf#page=7|L7, sl. 7]])

^thm

> [!theorem] Corollary
> Let $G$ be convex and let $\bigl\|\frac{\partial f}{\partial x}\bigr\|\leqslant M$ in $G$. Then $f\in\mathrm{Lip}_x(G)$ with Lipschitz constant $L=mM$. ([[Lec07.pdf#page=7|L7, sl. 7]])

^cor

> [!warning] ⟦S-L07P07⟧ The “criterion” on the slide is only a sufficient condition
> The slide is titled “Criterion of (local) Lipschitz continuity for functions”, but Theorem 2.3.1 states only the implication “$\Rightarrow$”; the converse is not on the slides. ([[Lec07.pdf#page=7|L7, sl. 7]])

> [!proof]- Proof (boards)
> Take $(t_0,x_0)\in G$, $\overline U\subset G$ (figure: a neighbourhood $U$ of the point $(t_0,x_0)$ in $G$).
> $$
> \frac{\partial f}{\partial x}\in C(G)\ \Rightarrow\ \Bigl\|\frac{\partial f}{\partial x}\Bigr\|\le M\ \text{in}\ \overline U\ \Rightarrow\ \Bigl|\frac{\partial f_i}{\partial x_j}(t,x)\Bigr|\le M\quad\forall(t,x)\in\overline U.
> $$
> We show that $U$ can be taken as the required neighbourhood and $L=n\cdot M$ (on the boards the dimension is denoted $n$). ([[Lec07.pdf#page=8|L7, sl. 8]])
>
> Consider $(t,\bar x)$ and $(t,\bar{\bar x})\in U$. We check that $|f(t,\bar x)-f(t,\bar{\bar x})|\le nM|\bar x-\bar{\bar x}|$, i.e. we show that $\forall i=1,\dots,n$: $|f_i(t,\bar x)-f_i(t,\bar{\bar x})|\le nM|\bar x-\bar{\bar x}|$.
>
> Consider the scalar function of the scalar argument $s$: $g(s):=f_i(t,\bar x+s(\bar{\bar x}-\bar x))$, $s\in[0,1]$. Clearly $g(0)=f_i(t,\bar x)$, $g(1)=f_i(t,\bar{\bar x})$. ([[Lec07.pdf#page=9|L7, sl. 9]])
> $$
> |f_i(t,\bar x)-f_i(t,\bar{\bar x})|=|g(0)-g(1)|=|g(1)-g(0)|\overset{\text{Lagrange's formula}}{=}|g'(\theta)(1-0)|=|g'(\theta)|;
> $$
> $$
> g(s)=f_i\Bigl(t,\begin{pmatrix}\bar x_1\\ \vdots\\ \bar x_m\end{pmatrix}+s\begin{pmatrix}\bar{\bar x}_1-\bar x_1\\ \vdots\\ \bar{\bar x}_m-\bar x_m\end{pmatrix}\Bigr),\qquad
> g'(s)=\sum_{j=1}^{n}\frac{\partial f_i}{\partial x_j}(\bar{\bar x}_j-\bar x_j)
> $$
> $$
> \Rightarrow\ |g'(s)|\le n\cdot M|\bar{\bar x}-\bar x|\ \Rightarrow\ |g(1)-g(0)|\le nM|\bar{\bar x}-\bar x|.\ ∎
> $$
> ([[Lec07.pdf#page=10|L7, sl. 10]])

^proof

![[Lec07_с08_область_U.png]]
