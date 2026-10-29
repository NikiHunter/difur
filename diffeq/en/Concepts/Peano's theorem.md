---
id: peano-theorem
type: theorem
aliases: [Theorem 1.1.1, Theorem 1.4.1, Peano existence theorem]
tags: [ode/peano]
sources: ["[[Lec01.pdf#page=11]]", "[[Lec01-en#^s11]]", "[[Lec04.pdf#page=7]]", "[[Lec04-en#^s7]]", "[[Lec05.pdf#page=4]]", "[[Lec05-en#^s4]]", "[[Lec05.pdf#page=5]]", "[[Lec05-en#^s5]]", "[[Lec05.pdf#page=6]]", "[[Lec05-en#^s6]]", "[[Lec05.pdf#page=8]]", "[[Lec05-en#^s8]]", "[[Lec05.pdf#page=11]]", "[[Lec05-en#^s11]]", "[[Lec05.pdf#page=15]]", "[[Lec05-en#^s15]]", "[[Lec05.pdf#page=17]]", "[[Lec05-en#^s17]]", "[[Lec05.pdf#page=18]]", "[[Lec05-en#^s18]]"]
prereqs: ["[[Cauchy problem]]", "[[Lemma on the equivalent integral equation]]", "[[Euler polygon]]", "[[Lemma on properties of Euler polygons]]", "[[Lemma on the inequality for Euler polygons]]", "[[Arzelà–Ascoli lemma]]", "[[Lemma on uniform boundedness and equicontinuity of Euler polygons]]"]
used_in: ["[[Existence theorem for equations in symmetric form]]"]
status: verified
---
# Peano's theorem

> [!theorem] Theorem 1.1.1 (Peano) — the statement of lecture 1
> Let $\dfrac{dy}{dx}=f(x,y)$, $f\in C(G)$ be given. Then for every point $(x_0,y_0)\in G$ there exists a solution of the Cauchy problem with initial data $(x_0,y_0)$. ([[Lec01.pdf#page=11|L1, sl. 11]])

^thm

> [!tip] Geometric meaning
> Whatever point of the set $G$ we choose, an integral curve passes through it. I.e. the whole domain $G$ is covered by integral curves. ([[Lec01.pdf#page=11|L1, sl. 11]])

> [!theorem] Theorem 1.4.1 (Peano's theorem) — the statement of §4
> $$
> \frac{dx}{dt}=f(t,x),\qquad f\in C(G),\qquad G\subset\mathbb{R}^2_{t,x} \qquad (1.4.1)
> $$
> Let $f\in C(G)$. Then $\forall(t_0,x_0)\in G$ there exists a solution of the Cauchy problem with initial data $(t_0,x_0)$. ([[Lec04.pdf#page=7|L4, sl. 7]], [[Lec05.pdf#page=4|L5, sl. 4]])

^thm2

> [!proof]- Beginning of the proof (boards of lecture 5)
> It is now enough for us to prove that $\exists$ a solution of the integral equation $\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds$ (by [[Lemma on the equivalent integral equation|Lemma 1.4.1]]).
>
> **1)** Construct in $G$ a rectangle $R=\{(t,x):|t-t_0|\le a,\ |x-x_0|\le b\}$; $a,b$ is chosen so that $R\subset G$. $R$ can always be constructed, since $G$ is a domain. $R$ is a bounded closed set $\Rightarrow$ $R$ is compact. ([[Lec05.pdf#page=5|L5, sl. 5]])
>
> $R\subset G$, $R$ is compact, $f\in C(G)$ $\Rightarrow$ $f\in C(R)$ and $f$ attains its largest and smallest values on $R$.
>
> **2)** $M:=\max\limits_{(t,x)\in R}|f(t,x)|$, $h:=\min\Bigl\{a,\dfrac bM\Bigr\}$. We prove that a solution of the integral equation exists on $[t_0,t_0+h]$.
>
> **3)** Consider the partition $[t_0,t_0+h]$: $t_0<t_1<t_2<\dots<t_k=t_0+h$ — and construct the [[Euler polygon|Euler polygon]]. ([[Lec05.pdf#page=6|L5, sl. 6]])

^proof-start

> [!proof]- Euler polygons and the choice of a subsequence
> Properties of the polygon: [[Lemma on properties of Euler polygons|Lemma 1.4.2]] ($g$ is defined on $[t_0,t_0+h]$, $(t,g(t))\in R$, $g(t)=x_0+\int_{t_0}^tg'(s)ds$) and [[Lemma on the inequality for Euler polygons|Lemma 1.4.3]] ($|g'(t)-f(t,g(t))|<\varepsilon$ for a fine partition). ([[Lec05.pdf#page=8|L5, sl. 8]], [[Lec05.pdf#page=11|sl. 11]])
>
> Now for each $n\in\mathbb{N}$ we construct on $[t_0,t_0+h]$ Euler polygons $g_n(t)$ such that $|g_n'(t)-f(t,g_n(t))|<\dfrac1n$. By [[Lemma on uniform boundedness and equicontinuity of Euler polygons|Lemma 1.4.5]] the sequence $\{g_n(t)\}$ is uniformly bounded and equicontinuous on $[t_0,t_0+h]$. By the [[Arzelà–Ascoli lemma|Arzelà–Ascoli lemma]] it has a uniformly convergent subsequence $\{g_{n_p}(t)\}$:
> $$
> g_{n_p}(t)\rightrightarrows\varphi(t),\qquad n\to\infty,\qquad t\in[t_0,t_0+h].
> $$
> ([[Lec05.pdf#page=15|L5, sl. 15]])

^proof-middle

> [!proof]- Completion of the proof (boards)
> $g_n(t)\rightrightarrows\varphi(t)$, $n\mapsto\infty$, $t\in[t_0,t_0+h]$ (on the board the subsequence is again denoted $g_n$).
>
> **1.** $\varphi\in C$, since $g_n\in C$, and the limit of continuous functions is continuous.
>
> **2.** $(t,g_n(t))\in R$; fix $t\in[t_0,t_0+h]$; as $n\mapsto\infty$: $(t,g_n(t))\to(t,\varphi(t))$ — “uniform continuity implies pointwise” (the meaning is uniform **convergence**, ⟦T-L05P17⟧). $R$ is closed, $R\subset G$ $\Rightarrow$ $(t,\varphi(t))\in R$ $\Rightarrow$ $(t,\varphi(t))\in G$.
>
> **3.** $g_n(t)=x_0+\displaystyle\int_{t_0}^{t}g_n'(s)ds$;
> $$
> \Bigl|\varphi(t)-x_0-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|=\Bigl|\varphi(t)-x_0\pm g_n(t)-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|\le
> $$
> ([[Lec05.pdf#page=17|L5, sl. 17]])
> $$
> \le\underbrace{|\varphi(t)-g_n(t)|}_{\to0,\ n\to\infty}+\Bigl|g_n(t)-x_0-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|\qquad\Bigl(\pm\int_{t_0}^{t}f(s,g_n(s))ds\Bigr).
> $$
> Recall that $g_n(t_0)=x_0$ $\forall n$ $\Rightarrow$ $\displaystyle\int_{t_0}^{t}g_n'(s)ds=g_n(t)-g_n(t_0)=g_n(t)-x_0$.
> $$
> \Bigl|\varphi(t)-x_0-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|\le\underbrace{|\varphi(t)-g_n(t)|}_{\to0}+\underbrace{\Bigl|\int_{t_0}^{t}\bigl(g_n'(s)-f(s,g_n(s))\bigr)ds\Bigr|}_{\to0}+\underbrace{\Bigl|\int_{t_0}^{t}\bigl[f(s,g_n(s))-f(s,\varphi(s))\bigr]ds\Bigr|}_{\to0}\quad(n\mapsto\infty).
> $$
> (in the middle term the board has $g_n'(t)$ — ⟦T-L05P18⟧). ∎ ([[Lec05.pdf#page=18|L5, sl. 18]])

^proof-end

> [!warning] ⟦T-L05P17⟧ “Uniform continuity” instead of “uniform convergence” (fix adopted, marked)
> On the board: “uniform continuity implies pointwise”. From the meaning of the step (getting $g_n(t)\to\varphi(t)$ at a fixed point from $g_n\rightrightarrows\varphi$) it is about **uniform convergence**. ([[Lec05.pdf#page=17|L5, sl. 17]])

> [!warning] ⟦T-L05P18⟧ The variable of integration (fix adopted, marked)
> In the middle term of the final estimate the board has $g_n'(t)$ under $\int\dots ds$; by the previous line ($\int_{t_0}^{t}g_n'(s)ds=g_n(t)-x_0$) it should be $g_n'(s)$. ([[Lec05.pdf#page=18|L5, sl. 18]])

> [!gap] What the slides do not prove
> - The solution is constructed only on $[t_0,t_0+h]$ (“We prove that a solution of the integral equation exists on $[t_0,t_0+h]$”, [[Lec05.pdf#page=6|L5, sl. 6]]); the slides do not treat the segment $[t_0-h,t_0]$ or the passage to an interval containing $t_0$.
> - Why each of the three terms tends to zero is only indicated on the board by arrows “$\to0$”.
