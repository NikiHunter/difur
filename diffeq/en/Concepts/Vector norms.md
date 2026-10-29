---
id: vector-norms
type: property
aliases: [Euclidean norm, maximum norm, equivalence of norms]
tags: [ode/normal-systems]
sources: ["[[Lec06.pdf#page=10]]", "[[Lec06-en#^s10]]", "[[Lec06.pdf#page=11]]", "[[Lec06-en#^s11]]"]
prereqs: []
used_in: ["[[Matrix norm]]", "[[Lipschitz condition]]"]
status: verified
---
# Vector norms

> [!definition] Norms of a vector (slide)
> $x=\begin{pmatrix}x_1\\ \vdots\\ x_m\end{pmatrix}\in\mathbb{R}^m$;
> $$
> \|x\|=\sqrt{x_1^2+x_2^2+\dots+x_m^2}\ \text{— the Euclidean norm of a vector;}\qquad |x|=\max_{1\leqslant i\leqslant m}|x_i|.
> $$
> ([[Lec06.pdf#page=10|L6, sl. 10]])

^def

> [!theorem] Inequality between the norms
> $$
> \frac{1}{\sqrt m}\|x\|\leqslant|x|\leqslant\|x\|
> $$
> ([[Lec06.pdf#page=10|L6, sl. 10]])

^thm

> [!proof]- Proof (board; the dimension is denoted $n$ on the board)
> $$
> |x|^2=\max_{1\le i\le n}|x_i|^2\le x_1^2+x_2^2+\dots+x_n^2\ \Rightarrow\ |x|\le\|x\|.
> $$
> On the other hand,
> $$
> \underbrace{x_1^2+x_2^2+\dots+x_n^2}_{\|x\|^2}\le n\cdot\underbrace{\max_{1\le i\le n}|x_i|^2}_{|x|^2}\ \Rightarrow\ \|x\|\le\sqrt n\,|x|.
> $$
> Thus $|x|\le\|x\|$ and $\|x\|\le\sqrt n\,|x|$ $\Rightarrow$ $\dfrac{1}{\sqrt n}\|x\|\le|x|\le\|x\|$. ∎ ([[Lec06.pdf#page=11|L6, sl. 11]])

^proof
