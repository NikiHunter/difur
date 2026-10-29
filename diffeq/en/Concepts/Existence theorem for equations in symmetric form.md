---
id: symmetric-form-existence
type: theorem
aliases: [Theorem 1.2.1]
tags: [ode/symmetric-form]
sources: ["[[Lec02.pdf#page=10]]", "[[Lec02-en#^s10]]", "[[Lec02.pdf#page=11]]", "[[Lec02-en#^s11]]"]
prereqs: ["[[Cauchy problem for an equation in symmetric form]]", "[[Singular point of an equation in symmetric form]]", "[[Peano's theorem]]"]
used_in: []
status: verified
---
# Existence theorem for equations in symmetric form

> [!theorem] Theorem 1.2.1
> Let the point $(x_0,y_0)\in G$ be a non-singular point of equation (1.2.1) and let $m,n\in C(G)$.
> $$
> \Downarrow
> $$
> There exists a solution of the Cauchy problem with initial data $(x_0,y_0)$. ([[Lec02.pdf#page=10|L2, sl. 10]])

^thm

> [!proof]- Proof (board)
> Let (to be definite) $n(x_0,y_0)\neq0$.
>
> $n\in C(G)$, $n(x_0,y_0)\neq0$ $\Rightarrow$ by the sign-preservation theorem for a continuous function we can claim that $\exists\,U(x_0,y_0)\subset G$: $n(x,y)\neq0$ $\forall(x,y)\in U(x_0,y_0)$.
>
> Further, $y'=\dfrac{dy}{dx}=-\dfrac{m(x,y)}{n(x,y)}=:f(x,y)$; $f(x,y)$ is defined in $U(x_0,y_0)$ and continuous in $U(x_0,y_0)$, since $m,n\in C(G)$ and $n\neq0$.
>
> $\Rightarrow$ by [[Peano's theorem|Peano's theorem]] $\Rightarrow$ $\exists$ a solution $y=y(x)$ on some interval $(a,b)\ni x_0$: $y(x_0)=y_0$. ∎ ([[Lec02.pdf#page=11|L2, sl. 11]])

^proof

![[Lec02_с11_окрестность.png]]
