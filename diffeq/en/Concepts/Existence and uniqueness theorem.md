---
id: existence-uniqueness-theorem
type: theorem
aliases: [Theorem 2.5.2]
tags: [ode/uniqueness]
sources: ["[[Lec10.pdf#page=8]]", "[[Lec10-en#^s8]]"]
prereqs: ["[[Picard's theorem]]", "[[Uniqueness theorem]]", "[[Criterion of local Lipschitz continuity]]"]
used_in: ["[[Existence and uniqueness theorem for LDE-n]]"]
status: verified
---
# Existence and uniqueness theorem

> [!theorem] Theorem 2.5.2
> Let a normal system be given
> $$
> \frac{dx}{dt}=f(t,x),\qquad G\subset\mathbb{R}^{n+1}_{t,x}
> $$
> such that $f\in C(G)$ and $\dfrac{\partial f}{\partial x}\in C(G)$.
>
> Then for $\forall(t_0,x_0)\in G$ there exists a solution of the Cauchy problem with initial data $(t_0,x_0)$, and $G$ is a uniqueness domain. ([[Lec10.pdf#page=8|L10, sl. 8]])

^thm

> [!gap] The slides do not give a proof of Theorem 2.5.2
> Only the statement is given.

> [!external] Addition beyond the lecture material
> The theorem is usually derived as follows: from $\frac{\partial f}{\partial x}\in C(G)$, by [[Criterion of local Lipschitz continuity|Theorem 2.3.1]], it follows that $f\in\mathrm{Lip}_{x,loc}(G)$; then [[Picard's theorem|Picard's theorem]] gives existence and [[Uniqueness theorem|Theorem 2.5.1]] gives uniqueness.
> Status: needs-check; this is not in the slides.
