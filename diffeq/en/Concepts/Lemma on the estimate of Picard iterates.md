---
id: picard-iterations-estimate
type: lemma
aliases: [Lemma 2.4.3, factorial estimate, properties of Picard iterates 2]
tags: [ode/picard]
sources: ["[[Lec08.pdf#page=11]]", "[[Lec08-en#^s11]]", "[[Lec08.pdf#page=12]]", "[[Lec08-en#^s12]]", "[[Lec08.pdf#page=13]]", "[[Lec08-en#^s13]]"]
prereqs: ["[[Lemma on properties of Picard iterates]]", "[[Theorem on Lipschitz functions on compact sets]]"]
used_in: ["[[Lemma on uniform convergence of Picard iterates]]", "[[Picard's theorem]]"]
status: verified
---
# Lemma on the estimate of Picard iterates

> [!theorem] Lemma 2.4.3
> For all $m=0,1,\dots$ the estimate holds
> $$
> |\varphi_{m+1}(t)-\varphi_m(t)|\leqslant\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}\qquad\forall t\in[t_0,t_0+h].
> $$
> ([[Lec08.pdf#page=11|L8, sl. 11]])

^thm

> [!proof]- Proof (boards) — induction on $m$
> **Base** $m=0$: $\varphi_0(t)\equiv x_0$, $\varphi_1(t)=x_0+\displaystyle\int_{t_0}^tf(s,\varphi_0(s))ds$;
> $$
> |\varphi_1(t)-\varphi_0(t)|=\Bigl|\int_{t_0}^{t}f(s,\varphi_0(s))ds\Bigr|\le M(t-t_0)=\frac{M\cdot L(t-t_0)}{L\cdot1!}\ ✓
> $$
> **Induction hypothesis:** the estimate holds for $0,1,\dots,m-1$. **Induction step:** $m-1\mapsto m$:
> $$
> |\varphi_{m+1}(t)-\varphi_m(t)|=\Bigl|\int_{t_0}^{t}f(s,\varphi_m(s))ds-\int_{t_0}^{t}f(s,\varphi_{m-1}(s))ds\Bigr|\le\int_{t_0}^{t}|f(s,\varphi_m(s))-f(s,\varphi_{m-1}(s))|ds\ \le
> $$
> $f\in\mathrm{Lip}_{x,loc}(G)$, $(s,\varphi_m(s))\in R\subset G$, $(s,\varphi_{m-1}(s))\in R\subset G$, $R$ is compact $\Rightarrow$ $f\in\mathrm{Lip}_x(K)$ ([[Theorem on Lipschitz functions on compact sets|Theorem 2.3.2]]) $\Rightarrow$ $|f(s,\varphi_m(s))-f(s,\varphi_{m-1}(s))|\le L|\varphi_m(s)-\varphi_{m-1}(s)|$. ([[Lec08.pdf#page=12|L8, sl. 12]])
> $$
> \le\int_{t_0}^{t}L|\varphi_m(s)-\varphi_{m-1}(s)|ds\ \le
> $$
> By the induction hypothesis $|\varphi_m(s)-\varphi_{m-1}(s)|\le\dfrac ML\dfrac{[L(s-t_0)]^m}{m!}$:
> $$
> \le\int_{t_0}^{t}L\cdot\frac ML\frac{[L(s-t_0)]^m}{m!}ds=\frac ML\frac{L^{m+1}}{m!}\int_{t_0}^{t}(s-t_0)^mds=\frac ML\frac{L^{m+1}}{m!}\frac{(s-t_0)^{m+1}}{m+1}\Bigg|_{t_0}^{t}=\frac ML\frac{L^{m+1}(t-t_0)^{m+1}}{(m+1)!}.\ ∎
> $$
> ([[Lec08.pdf#page=13|L8, sl. 13]])

^proof
