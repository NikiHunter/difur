---
id: picard-iterations-properties
type: lemma
aliases: [Lemma 2.4.2, properties of Picard iterates 1]
tags: [ode/picard]
sources: ["[[Lec08.pdf#page=8]]", "[[Lec08-en#^s8]]", "[[Lec08.pdf#page=9]]", "[[Lec08-en#^s9]]", "[[Lec08.pdf#page=10]]", "[[Lec08-en#^s10]]"]
prereqs: ["[[Picard iterates]]"]
used_in: ["[[Lemma on the limit of Picard iterates]]", "[[Lemma on the estimate of Picard iterates]]", "[[Picard's theorem]]"]
status: verified
---
# Lemma on properties of Picard iterates

> [!theorem] Lemma 2.4.2
> All Picard iterates $\varphi_m$ are defined and continuous on $[t_0,t_0+h]$ and
> $$
> (t,\varphi_m(t))\in R,\qquad\forall m\geqslant0,\qquad\forall t\in[t_0,t_0+h].
> $$
> ([[Lec08.pdf#page=8|L8, sl. 8]])

^thm

> [!proof]- Proof (boards) — induction on $m$
> **Base:** $m=0$. $\varphi_0(t)\equiv x_0$ is a constant, continuous function defined everywhere in $R$; $(t_0,\varphi(t_0))=(t_0,x_0)\in R$ ✓.
>
> **Induction hypothesis:** the statement of the lemma holds for $\varphi_0,\varphi_1,\varphi_2,\dots,\varphi_m$.
>
> **Induction step:** $m\mapsto m+1$: $\varphi_{m+1}(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds$.
> $(s,\varphi_m(s))\in R\subset G$ $\Rightarrow$ $f(s,\varphi_m(s))$ is defined; $\varphi_m$, $f$ are continuous $\Rightarrow$ $f(s,\varphi_m(s))$ is continuous $\Rightarrow$ $\int_{t_0}^tf(s,\varphi_m(s))ds$ is defined and continuous $\Rightarrow$ $\varphi_{m+1}$ is defined and continuous.
> $$
> (t,\varphi_{m+1}(t))\overset{?}{\in}R=\{(t,x)\in G:|t-t_0|\le a,\ |x-x_0|\le b\}
> $$
> ([[Lec08.pdf#page=9|L8, sl. 9]])
>
> $t\in[t_0,t_0+h]$ $\Rightarrow$ $|t-t_0|\le h\le a$;
> $$
> |\varphi_{m+1}(t)-x_0|=\Bigl|\int_{t_0}^{t}f(s,\varphi_m(s))ds\Bigr|\le\int_{t_0}^{t}\underbrace{|f(s,\varphi_m(s))|}_{\le M}ds\le\int_{t_0}^{t}M\,ds=M|t-t_0|\le M\cdot h\le b
> $$
> (since $t\in[t_0,t_0+h]$; the last inequality is by the choice of $h$). ∎ ([[Lec08.pdf#page=10|L8, sl. 10]])

^proof
