---
id: wronskian-theorem
type: theorem
aliases: [Theorem 3.2.2, Corollary 3.2.2, theorem on linear dependence of solutions of an HLDE-n]
tags: [ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=8]]", "[[Lec12-en#^s8]]", "[[Lec12.pdf#page=9]]", "[[Lec12-en#^s9]]", "[[Lec12.pdf#page=10]]", "[[Lec12-en#^s10]]", "[[Lec12.pdf#page=11]]", "[[Lec12-en#^s11]]", "[[Lec12.pdf#page=12]]", "[[Lec12-en#^s12]]"]
prereqs: ["[[Wronskian]]", "[[Linear dependence of functions]]", "[[Existence and uniqueness theorem for LDE-n]]", "[[Theorem on the linearity of the operator L]]"]
used_in: ["[[Real fundamental system of solutions]]", "[[Theorem on existence of a fundamental system]]", "[[Theorem on the general solution of an HLDE-n]]"]
status: verified
---
# Theorem on properties of the Wronskian

> [!theorem] Theorem 3.2.2
> The following three statements are equivalent:
> 1. $x_1(t),\dots,x_n(t)$ are linearly dependent $(a,b)$.
> 2. $\mathcal{W}(t)\equiv0$ $\forall t\in(a,b)$.
> 3. $\exists\,t_0\in(a,b)$: $\mathcal{W}(t_0)=0$.
>
> ([[Lec12.pdf#page=8|L12, sl. 8]])

^thm

> [!theorem] Corollary 3.2.2
> The following three statements are equivalent:
> 1. $x_1(t),\dots,x_n(t)$ are linearly independent $(a,b)$.
> 2. $\exists\,t_0\in(a,b)$: $\mathcal{W}(t_0)\neq0$.
> 3. $\mathcal{W}(t)\neq0$ $\forall t\in(a,b)$.
>
> ([[Lec12.pdf#page=8|L12, sl. 8]])

^cor

> [!proof]- Proof (boards): ① ⇒ ② ⇒ ③ ⇒ ①, “② ⇒ ③ is obvious”
> **① ⇒ ②.** $x_1(t),\dots,x_n(t)$ are linearly dependent on $(a,b)$ $\Rightarrow$ $\exists\,C_1,\dots,C_n\in\mathbb{R}$ such that $|C_1|+\dots+|C_n|\neq0$ and
> $$
> (*)\quad\begin{cases}C_1x_1(t)+C_2x_2(t)+\dots+C_nx_n(t)=0\quad\forall t\in(a,b)\\ C_1x_1'(t)+C_2x_2'(t)+\dots+C_nx_n'(t)=0\\ \dots\dots\dots\\ C_1x_1^{(n-1)}(t)+\dots+C_nx_n^{(n-1)}(t)=0\end{cases}
> $$
> ([[Lec12.pdf#page=9|L12, sl. 9]])
>
> Regard the system $(*)$ as a system of homogeneous linear algebraic equations in the unknowns $C_1,\dots,C_n$. We know: $C_1,\dots,C_n$ exist and at the same time $\neq0$ (since $|C_1|+\dots+|C_n|\neq0$ ⟦T-L12P10⟧) $\Rightarrow$ the determinant of the matrix of coefficients of $C_1,\dots,C_n$ equals $0$ $\Rightarrow$ $\mathcal{W}(t)=0$ $\forall t\in(a,b)$.
>
> **③ ⇒ ①.** Consider the algebraic system
> $$
> (**)\quad\begin{cases}C_1x_1(t_0)+\dots+C_nx_n(t_0)=0\\ C_1x_1'(t_0)+\dots+C_nx_n'(t_0)=0\\ \dots\dots\dots\\ C_1x_1^{(n-1)}(t_0)+\dots+C_nx_n^{(n-1)}(t_0)=0\end{cases}
> $$
> ([[Lec12.pdf#page=10|L12, sl. 10]])
>
> It is known that $\mathcal{W}(t_0)=0$ $\Rightarrow$ $\exists\,\tilde C_1,\dots,\tilde C_n$: $|\tilde C_1|+\dots+|\tilde C_n|\neq0$, which form a solution of the system $(**)$. Consider $x(t)=\tilde C_1x_1(t)+\dots+\tilde C_nx_n(t)$:
> 1. $x(t)$ is a solution of the HLDE-$n$;
> 2. $x(t_0)=\tilde C_1x_1(t_0)+\dots+\tilde C_nx_n(t_0)=0$ by ③, $x'(t_0)=0$, …, $x^{(n-1)}(t_0)=0$.
>
> But, on the other hand, $x^*(t)\equiv0$ is a solution of the HLDE-$n$. Compare $x(t)$ and $x^*(t)$. ([[Lec12.pdf#page=11|L12, sl. 11]])
>
> Note that $x^*(t_0)=0$, $(x^*)'(t_0)=0$, …, $(x^*)^{(n-1)}(t_0)=0$ $\Rightarrow$ by the uniqueness theorem for the Cauchy problem with initial data $(t_0,0,\dots,0)$ $\Rightarrow$ $x(t)\equiv x^*(t)=0$ $\Rightarrow$ $\tilde C_1x_1(t)+\dots+\tilde C_nx_n(t)\equiv0$ on $(a,b)$, $|\tilde C_1|+\dots+|\tilde C_n|\neq0$ $\Rightarrow$ $x_1(t),\dots,x_n(t)$ are linearly dependent. ∎
>
> **Corollary 3.2.2** follows because the negations of equivalent statements are also equivalent. ∎ ([[Lec12.pdf#page=12|L12, sl. 12]])

^proof

> [!warning] ⟦T-L12P10⟧ “$\geq0$” instead of “$\neq0$” (fix adopted, marked)
> In the parenthesis on the board: “since $|C_1|+\dots+|C_n|\geq0$”; on the previous board the same condition is written as $\neq0$ ([[Lec12.pdf#page=9|L12, sl. 9]]) — above it is written $\neq0$. ([[Lec12.pdf#page=10|L12, sl. 10]])
