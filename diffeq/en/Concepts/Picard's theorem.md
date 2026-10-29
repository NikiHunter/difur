---
id: picard-theorem
type: theorem
aliases: [Theorem 2.4.1, Picard's existence theorem]
tags: [ode/picard]
sources: ["[[Lec08.pdf#page=4]]", "[[Lec08-en#^s4]]", "[[Lec08.pdf#page=5]]", "[[Lec08-en#^s5]]", "[[Lec08.pdf#page=6]]", "[[Lec08-en#^s6]]", "[[Lec08.pdf#page=7]]", "[[Lec08-en#^s7]]", "[[Lec08.pdf#page=8]]", "[[Lec08-en#^s8]]", "[[Lec08.pdf#page=11]]", "[[Lec08-en#^s11]]", "[[Lec09.pdf#page=4]]", "[[Lec09-en#^s4]]", "[[Lec09.pdf#page=5]]", "[[Lec09-en#^s5]]", "[[Lec09.pdf#page=8]]", "[[Lec09-en#^s8]]", "[[Lec09.pdf#page=10]]", "[[Lec09-en#^s10]]"]
prereqs: ["[[Cauchy problem for a normal system]]", "[[Local Lipschitz condition]]", "[[Lemma on equivalent integral equations for systems]]", "[[Picard iterates]]", "[[Lemma on properties of Picard iterates]]", "[[Lemma on the estimate of Picard iterates]]", "[[Lemma on uniform convergence of Picard iterates]]", "[[Lemma on the limit of Picard iterates]]"]
used_in: ["[[Necessary and sufficient conditions for extending a solution]]", "[[Theorem on existence of a complete solution]]", "[[Existence and uniqueness theorem]]", "[[Existence and uniqueness theorem for LDE-n]]"]
status: verified
---
# Picard's theorem

$$
\frac{dx}{dt}=f(t,x),\qquad f:G\subset\mathbb{R}^{n+1}_{t,x}\to\mathbb{R}^n
$$
([[Lec08.pdf#page=4|L8, sl. 4]])

> [!theorem] Theorem 2.4.1 (Picard)
> Let $f\in C(G)$, $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$.
>
> Then for $\forall(t_0,x_0)\in G$ there exists a solution of the Cauchy problem for the normal system $\dfrac{dx}{dt}=f(t,x)$ with initial data $(t_0,x_0)$. ([[Lec08.pdf#page=4|L8, sl. 4]], [[Lec09.pdf#page=4|L9, sl. 4]])

^thm

> [!proof]- Beginning of the proof (boards)
> By [[Lemma on equivalent integral equations for systems|Lemma 2.4.1]] the Cauchy problem is equivalent to the integral equation $\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds$. ([[Lec08.pdf#page=5|L8, sl. 5]])
>
> $G$ is an open set $\Rightarrow$ $\exists\,a,b>0$: $R=\{(t,x):|t-t_0|\le a,\ |x-x_0|\le b\}\subset G$. By construction $R$ is closed and bounded $\Rightarrow$ $R$ is compact. $f\in C(G)$ (by assumption) $\Rightarrow$ $\exists M>0$: $\max\limits_{(t,x)\in R}|f(t,x)|\le M$
> $$
> \Downarrow\qquad\exists h:=\min\Bigl\{a,\frac bM\Bigr\}\ \Rightarrow\ [t_0-h,t_0+h]\ \text{is a Peano interval.}
> $$
> More precisely, we will work with $[t_0,t_0+h]$. ([[Lec08.pdf#page=6|L8, sl. 6]])
>
> We construct the sequence of [[Picard iterates|Picard approximations]] $\varphi_0(t),\varphi_1(t),\dots$: $\varphi_0(t)\equiv x_0$, $\varphi_{m+1}(t):=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds$. ([[Lec08.pdf#page=7|L8, sl. 7]])

^proof-start

> [!proof]- Outline of the next steps
> 1. [[Lemma on properties of Picard iterates|Lemma 2.4.2]]: all $\varphi_m$ are defined and continuous on $[t_0,t_0+h]$, and $(t,\varphi_m(t))\in R$. ([[Lec08.pdf#page=8|L8, sl. 8]])
> 2. [[Lemma on the estimate of Picard iterates|Lemma 2.4.3]]: $|\varphi_{m+1}(t)-\varphi_m(t)|\leqslant\dfrac ML\dfrac{[L(t-t_0)]^{m+1}}{(m+1)!}$. ([[Lec08.pdf#page=11|L8, sl. 11]])
> 3. [[Lemma on uniform convergence of Picard iterates|Lemma 2.4.4]]: $\varphi_m(t)\rightrightarrows\varphi(t)$ on $[t_0,t_0+h]$. ([[Lec09.pdf#page=5|L9, sl. 5]])
> 4. [[Lemma on the limit of Picard iterates|Lemma 2.4.5]]: $\varphi(t)$ is a solution of the integral equation. “And Picard's theorem is proved!” ([[Lec09.pdf#page=8|L9, sl. 8]], [[Lec09.pdf#page=10|sl. 10]])

^proof-end

> [!gap] What the slides do not prove
> The solution is constructed only on $[t_0,t_0+h]$ (“More precisely, we will work with $[t_0,t_0+h]$”, [[Lec08.pdf#page=6|L8, sl. 6]]); the segment $[t_0-h,t_0]$ is not treated.
