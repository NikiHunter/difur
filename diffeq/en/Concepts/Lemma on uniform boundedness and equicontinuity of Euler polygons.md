---
id: euler-polygons-equicontinuity-lemma
type: lemma
aliases: [Lemma 1.4.5]
tags: [ode/peano]
sources: ["[[Lec05.pdf#page=15]]", "[[Lec05-en#^s15]]", "[[Lec05.pdf#page=16]]", "[[Lec05-en#^s16]]"]
prereqs: ["[[Uniform boundedness and equicontinuity]]", "[[Lemma on properties of Euler polygons]]", "[[Lemma on the inequality for Euler polygons]]"]
used_in: ["[[Peano's theorem]]"]
status: verified
---
# Lemma on uniform boundedness and equicontinuity of Euler polygons

Now for every $n\in\mathbb{N}$ we build on $[t_0,t_0+h]$ Euler polygons $g_n(t)$ such that
$$
|g_n'(t)-f(t,g_n(t))|<\frac1n.
$$
([[Lec05.pdf#page=15|L5, sl. 15]])

> [!theorem] Lemma 1.4.5
> The constructed sequence of Euler polygons $\{g_n(t)\}$ is uniformly bounded and equicontinuous on $[t_0,t_0+h]$. ([[Lec05.pdf#page=15|L5, sl. 15]])

^thm

> [!proof]- Proof (board)
> $\{g_n(t)\}$ is a sequence of Euler polygons.
>
> **1)** $(t,g_n(t))\in R$ $\Rightarrow$ $|g_n(t)-x_0|\le b$, since by construction $R=\{|t-t_0|\le a,\ |x-x_0|\le b\}$ (figure: a rectangle with sides $2a$, $2b$)
> $$
> \Downarrow\qquad |g_n(t)|\le|x_0|+b=:N
> $$
> $\Rightarrow$ uniform boundedness is proved.
>
> **2)** Fix $\varepsilon>0$ and consider $\delta=\dfrac{\varepsilon}{M}$. Take $t$ and $t'\in[t_0,t_0+h]$ such that $|t-t'|<\delta$:
> $$
> \begin{rcases}g_n(t)=x_0+\displaystyle\int_{t_0}^{t}g_n'(s)ds\\ g_n(t')=x_0+\displaystyle\int_{t_0}^{t'}g_n'(s)ds\end{rcases}
> \Rightarrow\ |g_n(t)-g_n(t')|=\Bigl|\int_{t}^{t'}g_n'(s)ds\Bigr|\le M\cdot|t-t'|\le M\cdot\delta=\varepsilon
> $$
> $\Rightarrow$ on the board: “uniform boundedness is proved” — by the content of item 2 what is proved is **equicontinuity** ⟦F-L05P16⟧. ∎ ([[Lec05.pdf#page=16|L5, sl. 16]])

^proof

> [!warning] ⟦F-L05P16⟧ The closing phrase of the board (fix adopted, marked)
> In part 1 the closing word of the board was “read by meaning” as “equicontinuity”. The image shows “uniform boundedness is proved” at the end of item 2 — a slip: item 2 checks Definition 1.4.3 (equicontinuity). ([[Lec05.pdf#page=16|L5, sl. 16]])

Then by the [[Arzelà–Ascoli lemma|Arzelà–Ascoli lemma]] the sequence $\{g_n(t)\}$ has a uniformly convergent subsequence $\{g_{n_p}(t)\}$: $g_{n_p}(t)\rightrightarrows\varphi(t)$, $n\to\infty$, $t\in[t_0,t_0+h]$. ([[Lec05.pdf#page=15|L5, sl. 15]])
