---
id: multiple-root-lemma
type: lemma
aliases: [Lemma 3.3.2]
tags: [ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=8]]", "[[Lec13-en#^s8]]", "[[Lec13.pdf#page=9]]", "[[Lec13-en#^s9]]", "[[Lec13.pdf#page=10]]", "[[Lec13-en#^s10]]"]
prereqs: ["[[Characteristic polynomial]]"]
used_in: ["[[Euler's method]]"]
status: needs-check
---
# Lemma on a multiple root of the characteristic polynomial

> [!theorem] Lemma 3.3.2
> $\lambda_0$ is a root of $p_n(\lambda)$ of multiplicity $m>1$ $\quad\Rightarrow\quad$ $e^{\lambda t},te^{\lambda t},\dots,t^{m-1}e^{\lambda t}$ are solutions of the HLDE-$n$ ⟦A-L13P08⟧. ([[Lec13.pdf#page=8|L13, sl. 8]])

^thm

> [!proof]- Proof (boards)
> $$
> \frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}=t^ke^{\lambda t};\qquad
> L(t^ke^{\lambda t})=L\Bigl(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\Bigr)=
> \frac{d^n}{dt^n}\Bigl(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\Bigr)+a_1\frac{d^{n-1}}{dt^{n-1}}\Bigl(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\Bigr)+\dots+a_n\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}=
> $$
> $$
> =\frac{\partial^k}{\partial\lambda^k}\Bigl(\frac{d^n(e^{\lambda t})}{dt^n}\Bigr)+a_1\frac{\partial^k}{\partial\lambda^k}\Bigl(\frac{d^{n-1}(e^{\lambda t})}{dt^{n-1}}\Bigr)+\dots+a_n\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}
> =\frac{\partial^k}{\partial\lambda^k}\bigl[L(e^{\lambda t})\bigr]=\frac{\partial^k}{\partial\lambda^k}\bigl(e^{\lambda t}\cdot p_n(\lambda)\bigr)
> $$
> (the coefficients $a_1,\dots,a_n$ are brought under the sign $\partial^k/\partial\lambda^k$). Recall Leibniz's formula for the $k$-th derivative of a product of two functions:
> $$
> (u\cdot v)^{(k)}=\sum_{i=0}^{k}C_k^iu^{(i)}v^{(k-i)}=\sum_{i=0}^{k}\frac{k!}{i!(k-i)!}u^{(i)}v^{(k-i)}.
> $$
> ([[Lec13.pdf#page=9|L13, sl. 9]])
>
> Example: $k=1$: $(u\cdot v)'=\sum_{i=0}^{1}C_1^iu^{(i)}v^{(1-i)}=C_1^0u\cdot v'+C_1^1u'\cdot v=uv'+u'v$.
> $$
> L(t^ke^{\lambda t})=\sum_{i=0}^{k}C_k^i\,(p_n(\lambda))^{(i)}\cdot\frac{\partial^{(k-i)}}{\partial\lambda^{(k-i)}}(e^{\lambda t}),\qquad p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n.
> $$
> By hypothesis $\lambda_0$ is a root of $p_n(\lambda)$ of multiplicity $m>1$ $\Rightarrow$ if $k\le m-1$ and $\lambda=\lambda_0$: $p_n(\lambda_0)=p_n'(\lambda_0)=\dots=p_n^{(m-1)}(\lambda_0)=0$ $\Rightarrow$ for $k\le m-1$ $L(t^ke^{\lambda t})=0$. ∎ ([[Lec13.pdf#page=10|L13, sl. 10]])

^proof

> [!warning] ⟦A-L13P08⟧ Index of the root (open)
> In the statement the root is $\lambda_0$, while the functions are written with $\lambda$; by the proof (last line: $\lambda=\lambda_0$) the functions $e^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}$ are meant. ([[Lec13.pdf#page=8|L13, sl. 8]], [[Lec13.pdf#page=10|sl. 10]])
