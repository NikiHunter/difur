---
id: picard-limit-solves
type: lemma
aliases: [Lemma 2.4.5, completion of the proof of Picard's theorem]
tags: [ode/picard]
sources: ["[[Lec09.pdf#page=8]]", "[[Lec09-en#^s8]]", "[[Lec09.pdf#page=9]]", "[[Lec09-en#^s9]]", "[[Lec09.pdf#page=10]]", "[[Lec09-en#^s10]]"]
prereqs: ["[[Lemma on uniform convergence of Picard iterates]]", "[[Lemma on properties of Picard iterates]]", "[[Theorem on Lipschitz functions on compact sets]]"]
used_in: ["[[Picard's theorem]]"]
status: verified
---
# Lemma on the limit of Picard iterates

Handwritten note: $\{\varphi_m\}$ converges uniformly on $[t_0,t_0+h]$ $\Rightarrow$ $\exists\varphi(t)$: $\varphi_m(t)\rightrightarrows\varphi(t)$ on $[t_0,t_0+h]$, $m\mapsto\infty$. ([[Lec09.pdf#page=8|L9, sl. 8]])

> [!theorem] Lemma 2.4.5
> The function $\varphi(t)$ is a solution of the integral equation. ([[Lec09.pdf#page=8|L9, sl. 8]])

^thm

> [!proof]- Proof (boards)
> **1.** $\varphi_m$ are continuous, $\varphi$ is the uniform limit $\Rightarrow$ $\varphi$ is continuous ✓.
>
> **2.** Consider $t\in[t_0,t_0+h]$: $(t,\varphi_m(t))\in R$, as $m\mapsto\infty$ $\to(t,\varphi(t))$; $R$ is closed $\Rightarrow$ $(t,\varphi(t))\in R\subset G$ ✓.
>
> **3.** $\varphi_{m+1}(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds$; as $m\mapsto\infty$: $\varphi(t)=x_0+\ ?$ We prove that $\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds\xrightarrow[m\to\infty]{}\int_{t_0}^{t}f(s,\varphi(s))ds$. ([[Lec09.pdf#page=9|L9, sl. 9]])
>
> Consider the difference
> $$
> \Bigl|\int_{t_0}^{t}f(s,\varphi_m(s))ds-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|\le\int_{t_0}^{t}|f(s,\varphi_m(s))-f(s,\varphi(s))|ds\le\int_{t_0}^{t}L\,|\varphi_m(s)-\varphi(s)|ds\ \le
> $$
> ($f\in\mathrm{Lip}_{x,loc}(G)$, $(s,\varphi_m(s))\in R\subset G$, $(s,\varphi(s))\in R\subset G$, $R$ is compact $\Rightarrow$ $|f(s,\varphi_m(s))-f(s,\varphi(s))|\le L|\varphi_m(s)-\varphi(s)|$; $|\varphi_m(s)-\varphi(s)|\le\max_{t\in[t_0,t_0+h]}|\varphi_m(t)-\varphi(t)|$)
> $$
> \le L\max_{t\in[t_0,t_0+h]}|\varphi_m(t)-\varphi(t)|\cdot\underbrace{(t-t_0)}_{\le h}\xrightarrow[m\to\infty]{}0,\quad\text{since}\ \varphi_m\rightrightarrows\varphi.
> $$
> **And Picard's theorem is proved!** ☺ ∎ ([[Lec09.pdf#page=10|L9, sl. 10]])

^proof
