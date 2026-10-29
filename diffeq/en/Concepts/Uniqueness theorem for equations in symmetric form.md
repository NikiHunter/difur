---
id: symmetric-form-uniqueness
type: theorem
aliases: [Theorem 1.2.3, corollary on the unique integral curve]
tags: [ode/symmetric-form]
sources: ["[[Lec02.pdf#page=16]]", "[[Lec02-en#^s16]]", "[[Lec02.pdf#page=17]]", "[[Lec02-en#^s17]]", "[[Lec02.pdf#page=18]]", "[[Lec02-en#^s18]]"]
prereqs: ["[[Uniqueness point of an equation in symmetric form]]", "[[Uniqueness theorem for first-order ODEs]]"]
used_in: []
status: verified
---
# Uniqueness theorem for equations in symmetric form

> [!theorem] Theorem 1.2.3
> Let $m,n\in C^1(G)$, let $(x_0,y_0)\in G$ and let
> $$
> m(x_0,y_0)\cdot n(x_0,y_0)\neq0.
> $$
> Then $(x_0,y_0)$ is a uniqueness point for equation (1.2.1). ([[Lec02.pdf#page=16|L2, sl. 16]])

^thm

Handwritten note on the slide (the conditions of uniqueness theorem 1.1.2): $y'=f(x,y)$ $\Rightarrow$ $f\in C(G)$, $\dfrac{\partial f}{\partial y}\in C(G)$; the figure shows two curves touching at the point $(x_0,y_0)$. ([[Lec02.pdf#page=16|L2, sl. 16]])

> [!proof]- Proof (board)
> First we deal with equation (1.2.2): $y'=-\dfrac{m(x,y)}{n(x,y)}$ $\Rightarrow$ $-\dfrac{m(x,y)}{n(x,y)}\in C^1(G)$ $=:f(x,y)$;
> $$
> \frac{\partial f}{\partial y}=-\frac{\partial}{\partial y}\left(\frac{m(x,y)}{n(x,y)}\right)=-\frac{m_y\cdot n-m\cdot n_y}{n^2}\in C(U(x_0,y_0)),
> $$
> in which $m(x,y)\cdot n(x,y)\neq0$.
>
> $\Rightarrow$ by the uniqueness theorem for a first-order DE solved for the derivative, $\Rightarrow$ $(x^0,y^0)$ is a uniqueness point for (1.2.2).
>
> The case (1.2.3) is treated similarly. ∎ ([[Lec02.pdf#page=17|L2, sl. 17]])

^proof

> [!theorem] Corollary
> Let $m,n\in C^1(G)$, let $(x_0,y_0)\in G$ and let $m(x_0,y_0)\cdot n(x_0,y_0)\neq0$.
>
> Then exactly one integral curve passes through the point $(x_0,y_0)$. ([[Lec02.pdf#page=18|L2, sl. 18]])

^cor
