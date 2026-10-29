---
id: euler-polygon-inequality-lemma
type: lemma
aliases: [Lemma 1.4.3]
tags: [ode/peano]
sources: ["[[Lec05.pdf#page=11]]", "[[Lec05-en#^s11]]", "[[Lec05.pdf#page=12]]", "[[Lec05-en#^s12]]"]
prereqs: ["[[Euler polygon]]", "[[Lemma on properties of Euler polygons]]"]
used_in: ["[[Lemma on uniform boundedness and equicontinuity of Euler polygons]]", "[[Peano's theorem]]"]
status: verified
---
# Lemma on the inequality for Euler polygons

> [!theorem] Lemma 1.4.3
> Let $\forall\varepsilon>0$ $\exists\delta>0$ be such that for the partition
> $$
> t_0<t_1<\dots<t_k=t_0+h
> $$
> the inequality holds
> $$
> \max|t_{m+1}-t_m|<\delta,\qquad m=0,\dots,k-1.
> $$
> Then for the Euler polygon built on this partition the inequality holds
> $$
> |g'(t)-f(t,g(t))|<\varepsilon,\qquad t\in[t_0,t_0+h].
> $$
> ([[Lec05.pdf#page=11|L5, sl. 11]])

^thm

> [!proof]- Proof (board)
> $f\in C(R)$, $R\subset G$, $R$ is a closed bounded set $\Rightarrow$ $f$ is uniformly continuous on $R$
> $$
> \Rightarrow\ \forall\varepsilon>0\ \exists\Delta>0:\ \forall(t,x)\in R,\ (t',x')\in R\quad
> \begin{cases}|t-t'|<\Delta\\ |x-x'|<\Delta\end{cases}\Rightarrow\ |f(t,x)-f(t',x')|<\varepsilon.
> $$
> Now consider $\delta=\min\Bigl\{\Delta,\dfrac{\Delta}{M}\Bigr\}$; $t\in[t_0,t_0+h]$ $\Rightarrow$ $t\in[t_m,t_{m+1})$; $g'(t)=f(t_m,g(t_m))$;
> $$
> |g'(t)-f(t,g(t))|=|f(t_m,g(t_m))-f(t,g(t))|;
> $$
> $|t-t_m|<\delta\le\Delta$ by the hypothesis of the lemma;
> $$
> |g(t)-g(t_m)|=|\underbrace{f(t_m,g(t_m))}_{(t_m,g(t_m))\in R}|\cdot|t-t_m|\le M\cdot\delta\le M\cdot\frac{\Delta}{M}=\Delta
> $$
> $\Rightarrow$ $|g'(t)-f(t,g(t))|=|f(t_m,g(t_m))-f(t,g(t))|<\varepsilon$ ⟦T-L05P12⟧. ∎ ([[Lec05.pdf#page=12|L5, sl. 12]])

^proof

> [!warning] ⟦T-L05P12⟧ Index in the last line (fix adopted, marked)
> On the board the last line starts with $|g'(t_m)-f(t,g(t))|$; by the previous lines ($g'(t)=f(t_m,g(t_m))$ for $t\in[t_m,t_{m+1})$) what is estimated is $|g'(t)-f(t,g(t))|$. ([[Lec05.pdf#page=12|L5, sl. 12]])
