---
id: uniqueness-theorem
type: theorem
aliases: [Theorem 2.5.1, uniqueness theorem for normal systems]
tags: [ode/uniqueness]
sources: ["[[Lec10.pdf#page=4]]", "[[Lec10-en#^s4]]", "[[Lec10.pdf#page=5]]", "[[Lec10-en#^s5]]", "[[Lec10.pdf#page=6]]", "[[Lec10-en#^s6]]", "[[Lec10.pdf#page=7]]", "[[Lec10-en#^s7]]"]
prereqs: ["[[Uniqueness domain]]", "[[Gronwall's lemma]]", "[[Local Lipschitz condition]]", "[[Lemma on equivalent integral equations for systems]]"]
used_in: ["[[Theorem on existence of a complete solution]]", "[[Existence and uniqueness theorem]]"]
status: verified
---
# Uniqueness theorem

> [!theorem] Theorem 2.5.1
> Let a normal system be given
> $$
> \frac{dx}{dt}=f(t,x),\qquad G\subset\mathbb{R}^{n+1}_{t,x}
> $$
> such that $f\in C(G)$ and $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$.
>
> Then $G$ is a uniqueness domain. ([[Lec10.pdf#page=4|L10, sl. 4]])

^thm

> [!proof]- Proof (boards) — “by contradiction”
> Let $\varphi_1(t)$ and $\varphi_2(t)$ be solutions of the Cauchy problem with the same initial data $(t_0,x_0)$. More precisely: $\varphi_1(t)$ is a solution of the Cauchy problem with initial data $(t_0,x_0)$ on $(a_1,b_1)$; $\varphi_2(t)$ is a solution of the Cauchy problem with initial data $(t_0,x_0)$ on $(a_2,b_2)$.
>
> $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$ $\Rightarrow$ $\exists\,U(t_0,x_0)$, where $f\in\mathrm{Lip}_x(U(t_0,x_0))$ with constant $L$.
> $$
> \varphi_1(t)=x_0+\int_{t_0}^{t}f(s,\varphi_1(s))ds,\qquad\varphi_2(t)=x_0+\int_{t_0}^{t}f(s,\varphi_2(s))ds
> $$
> (indices restored — ⟦T-L10P05⟧)
> $t_0\in(a_1,b_1)$, $(t,\varphi_1(t))\in U(t_0,x_0)$ $\forall t\in(a_1,b_1)$; $t_0\in(a_2,b_2)$, $(t,\varphi_2(t))\in U(t_0,x_0)$ $\forall t\in(a_2,b_2)$. ([[Lec10.pdf#page=5|L10, sl. 5]])
>
> Consider $(\alpha,\beta)=(a_1,b_1)\cap(a_2,b_2)$. We show that $\varphi_1(t)\equiv\varphi_2(t)$ on $(\alpha,\beta)$.
> $$
> \underbrace{|\varphi_1(t)-\varphi_2(t)|}_{v(t)}=\Bigl|\int_{t_0}^{t}f(s,\varphi_1(s))ds-\int_{t_0}^{t}f(s,\varphi_2(s))ds\Bigr|.
> $$
> Consider $v(t)$ on $(\alpha,\beta)$ ($(s,\varphi_1(s))\in U(t_0,x_0)$, $(s,\varphi_2(s))\in U(t_0,x_0)$ $\Rightarrow$ $|f(s,\varphi_1(s))-f(s,\varphi_2(s))|\le L|\varphi_1(s)-\varphi_2(s)|$):
> $$
> 0\le v(t)\le\int_{t_0}^{t}|f(s,\varphi_1(s))-f(s,\varphi_2(s))|ds\le\int_{t_0}^{t}L|\varphi_1(s)-\varphi_2(s)|ds\le\Bigl|\int_{t_0}^{t}L\,v(s)ds\Bigr|.
> $$
> ([[Lec10.pdf#page=6|L10, sl. 6]])
>
> We are under the conditions of the corollary of [[Gronwall's lemma|Gronwall's lemma]] $\Rightarrow$ $v(t)\equiv0$ on $(\alpha,\beta)$ $\Rightarrow$ $\varphi_1(t)\equiv\varphi_2(t)$ on $(\alpha,\beta)$ $\Rightarrow$ $G$ is a uniqueness domain. ∎ ([[Lec10.pdf#page=7|L10, sl. 7]])

^proof

> [!warning] ⟦T-L10P05⟧ Missing indices (fix adopted, marked)
> On the board, in the second formula the integrand is $\varphi(s)$ and in the membership conditions $U$ it is $(t,\varphi(t))$ without indices; the meaning is $\varphi_2(s)$ and $(t,\varphi_1(t))$, $(t,\varphi_2(t))$. Above it is written with indices. ([[Lec10.pdf#page=5|L10, sl. 5]])

![[Lec10_s05_fig1.png]]
