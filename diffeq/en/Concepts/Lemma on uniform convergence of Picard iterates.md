---
id: picard-uniform-convergence
type: lemma
aliases: [Lemma 2.4.4, properties of Picard iterates 3]
tags: [ode/picard]
sources: ["[[Lec09.pdf#page=5]]", "[[Lec09-en#^s5]]", "[[Lec09.pdf#page=6]]", "[[Lec09-en#^s6]]", "[[Lec09.pdf#page=7]]", "[[Lec09-en#^s7]]"]
prereqs: ["[[Lemma on the estimate of Picard iterates]]"]
used_in: ["[[Lemma on the limit of Picard iterates]]", "[[Picard's theorem]]"]
status: verified
---
# Lemma on uniform convergence of Picard iterates

> [!theorem] Lemma 2.4.4
> The sequence $\{\varphi_m(t)\}$ converges uniformly on $[t_0,t_0+h]$. In other words, $\exists\varphi(t)$ such that $\forall t\in[t_0,t_0+h]$
> $$
> \varphi_m(t)\rightrightarrows\varphi(t)\quad\text{as}\quad m\to\infty.
> $$
> ([[Lec09.pdf#page=5|L9, sl. 5]])

^thm

> [!proof]- Proof (boards)
> Consider the series of functions $\varphi_0(t)+\displaystyle\sum_{m=1}^{\infty}[\varphi_m(t)-\varphi_{m-1}(t)]$.
>
> Note that the partial sum of the series has the form $\Sigma_k=\varphi_0(t)+(\varphi_1-\varphi_0)+(\varphi_2-\varphi_1)+\dots+(\varphi_k-\varphi_{k-1})=\varphi_k$. The series converges $\iff$ the sequence of partial sums $\Sigma_k$ converges $\iff$ $\{\varphi_k\}$ converges.
>
> We apply the Weierstrass test: $\sum\limits_{k=0}^{\infty}g_k(t)$, $|g_k(t)|\le a_k$ and $\sum\limits_{k=0}^{\infty}a_k$ converges $\Rightarrow$ $\sum\limits_{k=0}^{\infty}g_k(t)$ converges.
> $$
> |g_m(t)|=|\varphi_m(t)-\varphi_{m-1}(t)|\underset{\text{Lemma 2.4.3}}{\le}\frac ML\frac{[L(t-t_0)]^m}{m!}\underset{t\in[t_0,t_0+h]}{\le}\frac ML\frac{(Lh)^m}{m!}=:a_m.
> $$
> ([[Lec09.pdf#page=6|L9, sl. 6]])
> $$
> \sum_{m=1}^{\infty}a_m=\sum_{m=1}^{\infty}\frac ML\frac{(Lh)^m}{m!}=\frac ML\sum_{m=1}^{\infty}\frac{(Lh)^m}{m!}\le\frac ML\sum_{m=0}^{\infty}\frac{(Lh)^m}{m!}=\frac MLe^{Lh}\ \text{— converges}
> $$
> $\Rightarrow$ $\sum\limits_{m=1}^{\infty}(\varphi_m(t)-\varphi_{m-1}(t))$ converges $\Rightarrow$ $\varphi_0(t)+\sum\limits_{m=1}^{\infty}(\varphi_m(t)-\varphi_{m-1}(t))$ converges $\Rightarrow$ $\{\varphi_m\}$ converges.
>
> **And all the convergences are uniform!** ∎ ([[Lec09.pdf#page=7|L9, sl. 7]])

^proof
