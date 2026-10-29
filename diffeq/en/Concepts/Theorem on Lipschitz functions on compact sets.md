---
id: lipschitz-on-compacts
type: theorem
aliases: [Theorem 2.3.2, Lipschitz functions on compact sets]
tags: [ode/lipschitz]
sources: ["[[Lec07.pdf#page=11]]", "[[Lec07-en#^s11]]", "[[Lec07.pdf#page=12]]", "[[Lec07-en#^s12]]", "[[Lec07.pdf#page=13]]", "[[Lec07-en#^s13]]", "[[Lec07.pdf#page=14]]", "[[Lec07-en#^s14]]", "[[Lec07.pdf#page=15]]", "[[Lec07-en#^s15]]"]
prereqs: ["[[Local Lipschitz condition]]", "[[Lipschitz condition]]"]
used_in: ["[[Lemma on the limit of Picard iterates]]", "[[Lemma on the estimate of Picard iterates]]", "[[Theorem on a complete solution and a compact set]]"]
status: verified
---
# Theorem on Lipschitz functions on compact sets

> [!theorem] Theorem 2.3.2 (board “Lipschitz functions on compact sets”)
> Let $G\subset\mathbb{R}^{m+1}_{t,x}$, $f:G\mapsto\mathbb{R}^m$, $f\in C(G)$, $f\in\mathrm{Lip}_{x,loc}(G)$.
>
> Then on every compact set $K\subset G$ the function $f$ satisfies the Lipschitz condition, i.e. $f\in\mathrm{Lip}_x(K)$. ([[Lec07.pdf#page=11|L7, sl. 11]])

^thm

> [!proof]- Proof (boards)
> We argue by contradiction: $A\Rightarrow B\iff\neg B\Rightarrow\neg A$.
>
> $\exists K\subset G$: $\forall L>0$ $\exists(t,x_1)$ and $(t,x_2)\in K$ such that $|f(t,x_1)-f(t,x_2)|>L|x_1-x_2|$.
>
> Consider $\{L_m\}$: $L_m>0$, $L_m\to+\infty$ for $m\to+\infty$ $\Rightarrow$ there are $\{(t_m,\bar x_m)\}$, $\{(t_m,\bar{\bar x}_m)\}$ such that
> $$
> |f(t_m,\bar x_m)-f(t_m,\bar{\bar x}_m)|>L_m|\bar x_m-\bar{\bar x}_m|\qquad(*)
> $$
> $\{(t_{m_k},\bar x_{m_k})\}\subset K$ $\Rightarrow$ $(t_{m_k},\bar x_{m_k})\xrightarrow[k\to\infty]{}(t_0,\bar x_0)\in K$. From $\{(t_m,\bar{\bar x}_m)\}$ we pick the subsequence with the same indices $m_k$ as for $\{(t_{m_k},\bar x_{m_k})\}$. ([[Lec07.pdf#page=12|L7, sl. 12]])
>
> From the selected indices we pick a convergent subsequence $\{(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\}$: $(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\xrightarrow[\ell\to\infty]{}(t_0,\bar{\bar x}_0)\in K$.
>
> **1.** $\bar x_0=\bar{\bar x}_0=x_0$ $\Rightarrow$ $(t_0,x_0)\in K$; $f\in\mathrm{Lip}_{x,loc}(G)$ $\Rightarrow$ $\exists U\ni(t_0,x_0)$ and $\exists L_0>0$: $\forall(t,x_1),(t,x_2)\in U$
> $$
> |f(t,x_1)-f(t,x_2)|\le L_0|x_1-x_2|\qquad(**)\ \text{(holds here)}.
> $$
> ([[Lec07.pdf#page=13|L7, sl. 13]])
>
> On the other hand: $(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})\to(t_0,x_0)$, $(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\to(t_0,x_0)$, $\ell\to+\infty$, i.e. for sufficiently large $m$ the points $(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})$ and $(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})$ fall into $U$. But then $(*)$ contradicts $(**)$. ↯
>
> **2.** $\bar x_0\neq\bar{\bar x}_0$. Consider $\mathcal F(t,x,y)=\dfrac{|f(t,x)-f(t,y)|}{|x-y|}$; $\mathcal F$ is defined for the points $(t,x)\in G$, $(t,y)\in G$, $x\neq y$; $\mathcal F$ is continuous in some neighbourhood of $V(t_0,\bar x_0,\bar{\bar x}_0)$. ([[Lec07.pdf#page=14|L7, sl. 14]])
>
> $\Rightarrow$ $\exists\tilde L$: $\mathcal F\le\tilde L$ in $V$ (in some neighbourhood). But for sufficiently large $\ell$ $(t_{m_{k_\ell}},\bar x_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\in V$, and then
> $$
> \mathcal F(t_{m_{k_\ell}},\bar x_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})=\frac{|f(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})-f(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})|}{|\bar x_{m_{k_\ell}}-\bar{\bar x}_{m_{k_\ell}}|}\le\tilde L\qquad(***)
> $$
> And $(***)$ contradicts $(*)$. ↯ ∎ ([[Lec07.pdf#page=15|L7, sl. 15]])

^proof

![[Lec07_с11_компакт_K.png]]
