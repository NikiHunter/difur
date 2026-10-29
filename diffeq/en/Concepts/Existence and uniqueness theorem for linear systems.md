---
id: linear-system-existence-uniqueness
type: theorem
aliases: [Theorem 4.1.1, existence and uniqueness of solutions of a linear system]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=7]]", "[[Lec15-en#^s7]]"]
prereqs: ["[[Linear system of ODEs]]", "[[Uniqueness domain]]", "[[Complete solution]]"]
used_in: ["[[Theorem on properties of solutions of a homogeneous linear system]]", "[[Theorem on existence of a fundamental matrix]]", "[[Theorem on the general solution of a homogeneous linear system]]"]
status: verified
---
# Existence and uniqueness theorem for linear systems

> [!theorem] Theorem 4.1.1
> Let $\mathbb{P}(t),Q(t)\in C[a,b]$. Then
> 1. $\forall(t_0,x_0)\in(a,b)\times\mathbb{R}^n$ there exists a solution of the Cauchy problem.
> 2. $G=(a,b)\times\mathbb{R}^n$ is a uniqueness domain.
> 3. Every complete solution is defined on $(a,b)$.
>
> ([[Lec15.pdf#page=7|L15, sl. 7]])

^thm

> [!theorem] Corollary
> Let $\varphi_1$, $\varphi_2$ be solutions of a linear system on $(a,b)$, and let there exist $t_0\in(a,b)$ such that $\varphi_1(t_0)=\varphi_2(t_0)$. Then $\varphi_1\equiv\varphi_2$ on $(a,b)$. ([[Lec15.pdf#page=7|L15, sl. 7]])

^cor

> [!gap] The slides do not give a proof of Theorem 4.1.1 and its corollary
> Only the statements are given.

> [!external] Addition beyond the lecture material
> Items 1–2 are usually derived as in [[Existence and uniqueness theorem for LDE-n|Theorem 3.1.1]]: $f(t,x)=\mathbb{P}(t)x+Q(t)$ is continuous and $\frac{\partial f}{\partial x}=\mathbb{P}(t)$ is continuous, then [[Picard's theorem|Picard's theorem]] and [[Existence and uniqueness theorem|Theorem 2.5.2]] are applied; item 3 needs a separate estimate of the growth of the solution (for example, via [[Gronwall's lemma|Gronwall's lemma]]).
> Status: needs-check; this is not in the slides.
