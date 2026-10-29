---
id: gronwall-lemma
type: lemma
aliases: [Lemma 2.5.1, Gronwall's inequality, Grönwall's lemma]
tags: [ode/uniqueness]
sources: ["[[Lec09.pdf#page=12]]", "[[Lec09-en#^s12]]", "[[Lec09.pdf#page=13]]", "[[Lec09-en#^s13]]", "[[Lec09.pdf#page=14]]", "[[Lec09-en#^s14]]"]
prereqs: []
used_in: ["[[Uniqueness theorem]]"]
status: verified
---
# Gronwall's lemma

> [!theorem] Lemma 2.5.1 (Gronwall)
> Let a function $u(t)$ be continuous on $(a,b)$ and let there exist $t_0\in(a,b)$ and constants $\lambda,\mu\geqslant0$ such that
> $$
> 0\leqslant u(t)\leqslant\lambda+\mu\Bigl|\int_{t_0}^{t}u(s)ds\Bigr|.
> $$
> Then the estimate holds
> $$
> u(t)\leqslant\lambda e^{\mu|t-t_0|}.
> $$
> ([[Lec09.pdf#page=12|L9, sl. 12]])

^thm

> [!proof]- Proof (boards)
> To avoid fiddling with absolute values, consider $t\ge t_0$ $\Rightarrow$ $t\in[t_0,b)$:
> $$
> 0\le u(t)\le\boxed{\lambda+\mu\int_{t_0}^{t}u(s)ds}=:\mathcal F(t)\qquad\Bigl(\int_{t_0}^tu(s)ds=U(t)-U(t_0),\ U'(t)=u(t)\Bigr).
> $$
> $\mathcal F\in C^1$ (continuously differentiable);
> $$
> \mathcal F'(t)=\mu\cdot\Bigl(\int_{t_0}^{t}u(s)ds\Bigr)'_t=\mu\cdot u(t)\le\mu\cdot\mathcal F(t)\ \Rightarrow\ \mathcal F'(t)-\mu\mathcal F(t)\le0\ \Big|\cdot e^{-\mu(t-t_0)}
> $$
> $$
> \underbrace{e^{-\mu(t-t_0)}\bigl(\mathcal F'(t)-\mu\mathcal F(t)\bigr)}_{\frac{d}{dt}\left(e^{-\mu(t-t_0)}\mathcal F(t)\right)}\le0
> $$
> $\Rightarrow$ A profound conclusion $\Rightarrow$ the function $e^{-\mu(t-t_0)}\mathcal F(t)$ does not increase! ([[Lec09.pdf#page=13|L9, sl. 13]])
>
> Since $t\ge t_0$, by monotonicity (non-increase) $e^{-\mu(t-t_0)}\mathcal F(t)\le e^{-\mu(t_0-t_0)}\mathcal F(t_0)=\mathcal F(t_0)$;
> $$
> e^{-\mu(t-t_0)}\mathcal F(t)\le\mathcal F(t_0)\ \Big|\,e^{\mu(t-t_0)}\ \Rightarrow\ \mathcal F(t)\le e^{\mu(t-t_0)}\cdot\mathcal F(t_0),\quad\mathcal F(t_0)=\lambda\ \text{(by definition)}\ \Rightarrow\ \mathcal F(t)\le\lambda e^{\mu(t-t_0)}.
> $$
> Recall that $0\le u(t)\le\mathcal F(t)\le\lambda e^{\mu(t-t_0)}$. The case $t\le t_0$ is treated similarly. ∎ ([[Lec09.pdf#page=14|L9, sl. 14]])

^proof

> [!theorem] Corollary
> $\lambda\equiv0$, $0\le u(t)\le\mu\Bigl|\displaystyle\int_{t_0}^{t}u(s)ds\Bigr|$ $\Rightarrow$ $u(t)\equiv0$. ([[Lec09.pdf#page=14|L9, sl. 14]])

^cor
