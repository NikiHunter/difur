---
id: euler-polygon-properties-lemma
type: lemma
aliases: [Lemma 1.4.2]
tags: [ode/peano]
sources: ["[[Lec05.pdf#page=6]]", "[[Lec05-en#^s6]]", "[[Lec05.pdf#page=8]]", "[[Lec05-en#^s8]]", "[[Lec05.pdf#page=9]]", "[[Lec05-en#^s9]]", "[[Lec05.pdf#page=10]]", "[[Lec05-en#^s10]]"]
prereqs: ["[[Euler polygon]]"]
used_in: ["[[Lemma on the inequality for Euler polygons]]", "[[Lemma on uniform boundedness and equicontinuity of Euler polygons]]", "[[Peano's theorem]]"]
status: verified
---
# Lemma on properties of Euler polygons

> [!tip] Notation (slide)
> $R:=\{(t,x):|t-t_0|\leqslant a,\ |x-x_0|\leqslant b\}\subset G$; $R$ is a closed bounded set; $f\in C(G)$ $\Rightarrow$ $f\in C(R)$. Denote $\max\limits_R|f(t,x)|=M$ and $h=\min\{a,\frac bM\}$ ⟦S-L05P08⟧. ([[Lec05.pdf#page=8|L5, sl. 8]])

> [!theorem] Lemma 1.4.2
> Let $t_0<t_1<\dots<t_k=t_0+h$. Then the Euler polygon $g(t)$ has the following properties:
> 1. $g(t)$ is defined on $[t_0,t_0+h]$;
> 2. $(t,g(t))\in R$, $t\in[t_0,t_0+h]$;
> 3. $g(t)=x_0+\displaystyle\int_{t_0}^{t}g'(s)ds$, $t\in[t_0,t_0+h]$.
>
> ([[Lec05.pdf#page=8|L5, sl. 8]])

^thm

> [!proof]- Proof (boards)
> We prove the lemma for $[t_0,t_m]$, $m=1,2,\dots,k-1$, and then argue by induction on $m$.
>
> **Base** ($m=1$): $[t_0,t_1]$ $\Rightarrow$ on $[t_0,t_1]$ $g(t)=x_0+f(t_0,x_0)(t-t_0)$ $\Rightarrow$ $g(t)$ is defined $\Rightarrow$ 1) ✓.
>
> 3) $g'(t)=f(t_0,x_0)$, $t\in[t_0,t_1)$; $x_0+\displaystyle\int_{t_0}^{t}g'(s)ds=x_0+\int_{t_0}^{t}f(t_0,x_0)ds=x_0+f(t_0,x_0)(t-t_0)=g(t)$ ✓.
>
> 2) $(t_0,x_0)\in R$ $\Rightarrow$ $|f(t_0,x_0)|\le M$;
> $$
> |g(t)-x_0|=\Bigl|\int_{t_0}^{t}g'(s)ds\Bigr|=\Bigl|\int_{t_0}^{t}f(t_0,x_0)ds\Bigr|\le|f(t_0,x_0)|\cdot|t-t_0|\le M\cdot h\le M\cdot\frac bM=b;
> $$
> $(t,g(t))$: $|t-t_0|\le h\le a$, $|g(t)-x_0|\le b$ $\Rightarrow$ $(t,g(t))\in R$ ✓. So the induction base ($m=1$) is checked! ([[Lec05.pdf#page=9|L5, sl. 9]])
>
> **Induction hypothesis:** on the intervals $[t_0,t_m]$ the three statements of the lemma are proved.
>
> **Induction step:** $[t_0,t_m]\longmapsto[t_0,t_{m+1}]$. $(t_m,g(t_m))\in R\subset G$; $g'(t)=f(t_m,g(t_m))$ $\forall t\in[t_m,t_{m+1})$; item 3) is proved as in the base.
>
> 2) $(t,g(t))$: $|t-t_0|\le h\le a$; $|g(t)-x_0|=\Bigl|\displaystyle\int_{t_0}^{t}g'(s)ds\Bigr|$. On $[t_0,t]$ for $t\in[t_0,t_{m+1}]$ the function $g'(s)$ is piecewise constant and takes the values $f(t_0,x_0),\ f(t_1,g(t_1)),\ \dots,\ f(t_m,g(t_m))$ (points $\in R$)
> $$
> \Rightarrow\ \Bigl|\int_{t_0}^{t}g'(s)ds\Bigr|\le M(t-t_0)\le Mh\le b.
> $$
> Thus $|t-t_0|\le h\le a$, $|g(t)-x_0|\le Mh\le b$ $\Rightarrow$ $(t,g(t))\in R$. ∎ ([[Lec05.pdf#page=10|L5, sl. 10]])

^proof

> [!warning] ⟦S-L05P08⟧ Typo $b/m$ (fix adopted, marked)
> The typeset slide has $h=\min\{a,\frac bm\}$ with a lowercase $m$, although $M=\max_R|f|$ is defined above; the board ([[Lec05.pdf#page=6|L5, sl. 6]]) and the estimate $M\cdot h\le M\cdot\frac bM=b$ ([[Lec05.pdf#page=9|sl. 9]]) have $\frac bM$. Here $h=\min\{a,\frac bM\}$ is used. ([[Lec05.pdf#page=8|L5, sl. 8]])
