---
id: homogeneous-general-solution
type: theorem
aliases: [Theorem 3.2.4, Corollary 3.2.3, general solution of an HLDE-n, an FSS is a basis]
tags: [ode/linear-homogeneous]
sources: ["[[Lec13.pdf#page=4]]", "[[Lec13-en#^s4]]", "[[Lec13.pdf#page=5]]", "[[Lec13-en#^s5]]", "[[Lec13.pdf#page=6]]", "[[Lec13-en#^s6]]", "[[Lec13.pdf#page=7]]", "[[Lec13-en#^s7]]"]
prereqs: ["[[Fundamental system of solutions]]", "[[Theorem on properties of the Wronskian]]", "[[Existence and uniqueness theorem for LDE-n]]", "[[Theorem on the linearity of the operator L]]"]
used_in: ["[[Euler's method]]", "[[Theorem on the general solution of an ILDE-n]]"]
status: verified
---
# Theorem on the general solution of an HLDE-n

> [!theorem] Theorem 3.2.4
> Let $\varphi_1,\dots,\varphi_n$ be a fundamental system of solutions of the HLDE-$n$.
>
> Then for every solution $x(t)$ of the HLDE-$n$ there exists a *unique* set of constants $c_1,\dots,c_n$ such that
> $$
> x(t)=c_1\varphi_1(t)+\dots+c_n\varphi_n(t).
> $$
> ([[Lec13.pdf#page=4|L13, sl. 4]])

^thm

> [!theorem] Corollary 3.2.3
> An FSS is a basis of the linear space of solutions of the HLDE-$n$.
>
> **Conclusion:** to find all solutions of the HLDE-$n$ it is enough to find an FSS. ([[Lec13.pdf#page=4|L13, sl. 4]])

^cor

> [!proof]- Proof (boards)
> Consider $x(t)$, an arbitrary solution of the HLDE-$n$, and take an arbitrary point $t_0\in(a,b)$. Set up the linear algebraic system with unknowns $c_1,\dots,c_n$:
> $$
> \begin{cases}c_1\varphi_1(t_0)+\dots+c_n\varphi_n(t_0)=x(t_0)\\ c_1\varphi_1'(t_0)+\dots+c_n\varphi_n'(t_0)=x'(t_0)\\ \dots\dots\dots\\ c_1\varphi_1^{(n-1)}(t_0)+\dots+c_n\varphi_n^{(n-1)}(t_0)=x^{(n-1)}(t_0)\end{cases}
> $$
> $\Rightarrow$ the determinant of the coefficient matrix of this system
> $$
> \begin{vmatrix}\varphi_1(t_0)&\dots&\varphi_n(t_0)\\ \varphi_1'(t_0)&\dots&\varphi_n'(t_0)\\ \dots&\dots&\dots\\ \varphi_1^{(n-1)}(t_0)&\dots&\varphi_n^{(n-1)}(t_0)\end{vmatrix}\neq0\ \Rightarrow
> $$
> ([[Lec13.pdf#page=5|L13, sl. 5]])
>
> $\Rightarrow$ $\exists$ a unique set $\tilde c_1,\dots,\tilde c_n$, and $\tilde x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)$ is a solution of the HLDE-$n$ as a linear combination of solutions;
> $$
> \left.\begin{array}{l}\tilde x(t_0)=\tilde c_1\varphi_1(t_0)+\dots+\tilde c_n\varphi_n(t_0)=x(t_0)\\ \tilde x'(t_0)=x'(t_0)\\ \dots\dots\\ \tilde x^{(n-1)}(t_0)=x^{(n-1)}(t_0)\end{array}\right\}\Rightarrow\ \text{by the uniqueness theorem}\ \tilde x(t)\equiv x(t)
> $$
> $\Rightarrow$ $x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)$. We now prove that such an expansion is unique. ([[Lec13.pdf#page=6|L13, sl. 6]])
>
> Suppose there exist $x(t)=c_1\varphi_1(t)+\dots+c_n\varphi_n(t)$ and $x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)$ $\Rightarrow$ $0=(c_1-\tilde c_1)\varphi_1(t)+\dots+(c_n-\tilde c_n)\varphi_n(t)$; $\varphi_1,\dots,\varphi_n$ are linearly independent $\Rightarrow$ $c_1-\tilde c_1=0$, …, $c_n-\tilde c_n=0$ $\Rightarrow$ the expansion in $(\varphi_1,\dots,\varphi_n)$ is unique. ∎ ([[Lec13.pdf#page=7|L13, sl. 7]])

^proof
