---
id: fundamental-matrix-existence
type: theorem
aliases: [Theorem 4.2.3, existence of a fundamental matrix]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=16]]", "[[Lec15-en#^s16]]", "[[Lec15.pdf#page=17]]", "[[Lec15-en#^s17]]"]
prereqs: ["[[Fundamental matrix]]", "[[Theorem on properties of solutions of a homogeneous linear system]]", "[[Existence and uniqueness theorem for linear systems]]"]
used_in: []
status: verified
---
# Theorem on existence of a fundamental matrix

> [!theorem] Theorem 4.2.3
> A fundamental matrix exists. ([[Lec15.pdf#page=16|L15, sl. 16]])

^thm

> [!proof]- Proof (board)
> Consider $e_i=(0,\dots,1,\dots,0)^T$ (the one in the $i$-th position), $1\le i\le n$; fix $t_0\in(a,b)$. By the existence theorem for the solution of the Cauchy problem with initial data $(t_0,e_i)$ $\Rightarrow$ $\exists\,x_i(t)$: $x_i(t_0)=e_i$. Form the matrix $\Phi(t)=(x_1(t)\ x_2(t)\ \dots\ x_n(t))$:
> $$
> \det\Phi(t_0)=W(t_0)=\det(e_1\ e_2\ \dots\ e_n)=\det E=1\neq0
> $$
> $\Rightarrow$ $x_1(t),\dots,x_n(t)$ are linearly independent $\Rightarrow$ $\Phi(t)$ is a fundamental matrix. ∎ ([[Lec15.pdf#page=17|L15, sl. 17]])

^proof
