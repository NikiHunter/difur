---
id: homogeneous-system-general-solution
type: theorem
aliases: [Theorem 4.2.4, "x(t) = Φ(t)c"]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=18]]", "[[Lec15-en#^s18]]", "[[Lec15.pdf#page=19]]", "[[Lec15-en#^s19]]"]
prereqs: ["[[Fundamental matrix]]", "[[Existence and uniqueness theorem for linear systems]]", "[[Theorem on properties of solutions of a homogeneous linear system]]"]
used_in: ["[[Theorem on the general form of a fundamental matrix]]", "[[Theorem on the general solution of an inhomogeneous linear system]]"]
status: verified
---
# Theorem on the general solution of a homogeneous linear system

> [!theorem] Theorem 4.2.4
> Let $\Phi(t)$ be a fundamental matrix. For every solution $x(t)$ of the homogeneous linear system $\exists$ a unique vector $c\in\mathbb{R}^n$ such that
> $$
> x(t)=\Phi(t)\cdot c.
> $$
> ([[Lec15.pdf#page=18|L15, sl. 18]])

^thm

> [!proof]- Proof (board)
> Let $x(t)$ be some solution of the homogeneous linear system and let $t_0\in(a,b)$. Consider the linear algebraic system $\Phi(t_0)\cdot C=x(t_0)$. $\det\Phi(t_0)=W(t_0)\neq0$ $\Rightarrow$ $\exists!$ a solution $C^*\in\mathbb{R}^n$: $\Phi(t_0)\cdot C^*=x(t_0)$. Consider $\varphi(t)=\Phi(t)\cdot C^*$:
> $$
> \left.\begin{array}{l}\varphi(t_0)=\Phi(t_0)\cdot C^*=x(t_0)\\ \varphi(t)\ \text{is a solution of the homogeneous linear system}\end{array}\right\}\Rightarrow\ \text{by uniqueness}\ \varphi(t)\equiv x(t)\ \forall t.\ ∎
> $$
> ([[Lec15.pdf#page=19|L15, sl. 19]])

^proof
